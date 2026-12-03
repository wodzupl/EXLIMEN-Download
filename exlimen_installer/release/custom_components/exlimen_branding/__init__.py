"""Custom Branding: your name, logo and colors on Home Assistant's login page, loading screen and PWA.

Version 2: configured from a "Branding" panel in the sidebar (upload images, pick colors, save). A `exlimen_branding:`
block in configuration.yaml (version 1.x) is still read once and imported.
"""
from __future__ import annotations

import asyncio
import base64
import binascii
import hashlib
import json
import logging
from pathlib import Path

from aiohttp import web
import voluptuous as vol

from homeassistant.components import frontend, panel_custom, websocket_api
from homeassistant.components.http import HomeAssistantView
from homeassistant.config_entries import SOURCE_IMPORT, ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.start import async_at_start
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType

from .assets import (
    BASE_URL,
    DEFAULTS,
    MAX_UPLOAD,
    build_css,
    build_js,
    build_manifest,
    clean_settings,
    validated_raster,
    normalize,
    rewrite_html,
)

from .theme_studio import FILENAME, atomic_write, generate, restore, theme_name

DOMAIN = "exlimen_branding"
PANEL_PATH = "exlimen-branding"
KINDS = ("logo", "icon", "icon_maskable")
_LOGGER = logging.getLogger(__name__)
_CACHE_SHORT = {"Cache-Control": "no-cache", "X-Content-Type-Options": "nosniff"}
_NO_STORE = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}
BACKUP_LIMIT = MAX_UPLOAD
SETTINGS_LIMIT = 500_000
_EXT_TYPE = {"png": "image/png", "jpg": "image/jpeg", "webp": "image/webp"}

CONFIG_SCHEMA = vol.Schema(
    {
        DOMAIN: vol.Schema(
            {
                vol.Optional("name"): cv.string,
                vol.Optional("short_name"): cv.string,
                vol.Optional("logo"): cv.string,
                vol.Optional("icon"): cv.string,
                vol.Optional("icon_maskable"): cv.string,
                vol.Optional("background_color"): cv.string,
                vol.Optional("accent_color"): cv.string,
                vol.Optional("text_color"): cv.string,
                vol.Optional("loading_text"): cv.string,
                vol.Optional("welcome_text"): cv.string,
                vol.Optional("footer_link"): cv.string,
                vol.Optional("footer_link_value"): cv.string,
                vol.Optional("hide_ha_logo"): cv.boolean,
                vol.Optional("hide_open_home_foundation"): cv.boolean,
                vol.Optional("sidebar_title"): cv.boolean,
                vol.Optional("tab_title"): cv.boolean,
            }
        )
    },
    extra=vol.ALLOW_EXTRA,
)


# --------------------------------------------------------------------------- state helpers
def _state(hass: HomeAssistant) -> dict:
    return hass.data.setdefault(DOMAIN, {"entry": None, "yaml": None, "hooks": []})


def _mutation_lock(hass: HomeAssistant) -> asyncio.Lock:
    """Serialize administrative operations involving settings and on-disk files."""
    return _state(hass).setdefault("mutation_lock", asyncio.Lock())


def _entry(hass: HomeAssistant) -> ConfigEntry | None:
    return _state(hass)["entry"]


def _settings(hass: HomeAssistant) -> dict:
    """Current effective settings (stored in the config entry; YAML only until it is imported)."""
    st = _state(hass)
    raw = dict(st["entry"].data) if st["entry"] else dict(st["yaml"] or {})
    return normalize(raw)


def _files_dir(hass: HomeAssistant) -> Path:
    return Path(hass.config.path("exlimen_branding"))


def _find_file(folder: Path, kind: str) -> Path | None:
    for ext in _EXT_TYPE:
        candidate = folder / f"{kind}.{ext}"
        if candidate.is_file() and not candidate.is_symlink():
            return candidate
    return None


def _save_file(folder: Path, kind: str, ext: str, data: bytes) -> None:
    if kind not in KINDS or ext not in _EXT_TYPE:
        raise ValueError("Invalid image target")
    folder.mkdir(parents=True, exist_ok=True)
    atomic_write(folder / f"{kind}.{ext}", data)
    for old in _EXT_TYPE:
        if old != ext:
            (folder / f"{kind}.{old}").unlink(missing_ok=True)


def _checked_upload(folder, kind, ext, data):
    total = len(data)
    for other in KINDS:
        if other != kind and (path := _find_file(folder, other)) is not None:
            total += path.stat().st_size
    if total > BACKUP_LIMIT:
        raise ValueError("Total images exceed 4 MiB backup limit")
    _save_file(folder, kind, ext, data)


def _delete_files(folder: Path) -> None:
    for kind in KINDS:
        for ext in _EXT_TYPE:
            (folder / f"{kind}.{ext}").unlink(missing_ok=True)


# --------------------------------------------------------------------------- HTTP views
class _DynamicAsset(HomeAssistantView):
    """CSS / JS / manifest generated from the current settings. Public: the login page needs it before sign-in."""

    requires_auth = False
    cors_allowed = False

    def __init__(self, hass: HomeAssistant, url: str, name: str, builder, content_type: str) -> None:
        self.url = url
        self.name = name
        self._hass = hass
        self._builder = builder
        self._type = content_type

    async def get(self, request: web.Request) -> web.Response:
        if _entry(self._hass) is None:
            return web.Response(status=404, headers=_NO_STORE)
        return web.Response(text=self._builder(_settings(self._hass)), content_type=self._type, headers=_CACHE_SHORT)


class _PanelJs(HomeAssistantView):
    requires_auth = False
    cors_allowed = False
    url = f"{BASE_URL}/panel.js"
    name = "exlimen_branding:panel_js"

    def __init__(self, hass: HomeAssistant) -> None:
        self._hass = hass
        self._text: str | None = None

    async def get(self, request: web.Request) -> web.Response:
        if _entry(self._hass) is None:
            return web.Response(status=404, headers=_NO_STORE)
        if self._text is None:
            path = Path(__file__).parent / "frontend" / "panel.js"
            self._text = await self._hass.async_add_executor_job(path.read_text, "utf-8")
        return web.Response(text=self._text, content_type="text/javascript", headers=_CACHE_SHORT)


class _Files(HomeAssistantView):
    """The images uploaded in the panel (public, versioned with ?v=<hash>)."""

    requires_auth = False
    cors_allowed = False
    url = BASE_URL + "/files/{kind}"
    name = "exlimen_branding:files"

    def __init__(self, hass: HomeAssistant) -> None:
        self._hass = hass

    async def get(self, request: web.Request, kind: str) -> web.StreamResponse:
        if _entry(self._hass) is None or kind not in KINDS:
            return web.Response(status=404, headers=_NO_STORE)
        path = await self._hass.async_add_executor_job(_find_file, _files_dir(self._hass), kind)
        if path is None or _entry(self._hass) is None:
            return web.Response(status=404, headers=_NO_STORE)
        return web.FileResponse(path, headers={**_CACHE_SHORT, "Content-Type": _EXT_TYPE[path.suffix[1:]]})


class _Upload(HomeAssistantView):
    """Upload one image (admin only). The body is the raw image file."""

    requires_auth = True
    url = "/api/exlimen_branding/upload/{kind}"
    name = "api:exlimen_branding:upload"

    def __init__(self, hass: HomeAssistant) -> None:
        self._hass = hass

    async def post(self, request: web.Request, kind: str) -> web.Response:
        user = request.get("hass_user")
        if user is None or not user.is_admin:
            return self.json_message("Admin access required", 403)
        entry = _entry(self._hass)
        if kind not in KINDS or entry is None:
            return self.json_message("Unknown image kind or integration not set up", 400)
        if request.content_length is not None and request.content_length > MAX_UPLOAD:
            return self.json_message("File too large (max 4 MiB)", 413)
        # Enforce the limit even for chunked requests without Content-Length.
        buffer = bytearray()
        async for chunk in request.content.iter_chunked(64 * 1024):
            if len(buffer) + len(chunk) > MAX_UPLOAD:
                return self.json_message("File too large (max 4 MiB)", 413)
            buffer.extend(chunk)
        data = bytes(buffer)
        del buffer
        ext = await self._hass.async_add_executor_job(validated_raster, data)
        if ext is None:
            return self.json_message("Invalid raster image (PNG, JPEG or WebP, max 4096 px / 16 MP)", 400)
        async with _mutation_lock(self._hass):
            if _entry(self._hass) is not entry:
                return self.json_message("Branding not loaded", 409)
            try:
                await self._hass.async_add_executor_job(_checked_upload, _files_dir(self._hass), kind, ext, data)
            except ValueError as err:
                return self.json_message(str(err), 413)
            except OSError:
                _LOGGER.exception("EXLIMEN image upload failed")
                return self.json_message("Image write failed", 500)
            if _entry(self._hass) is not entry:
                return self.json_message("Branding not loaded", 409)
            url = f"{BASE_URL}/files/{kind}?v={hashlib.sha1(data).hexdigest()[:8]}"
            self._hass.config_entries.async_update_entry(entry, data={**entry.data, kind: url})
        return self.json({"url": url})


# Synchronize only explicitly selected global presets; preserve user preferences.
async def _sync_theme(hass: HomeAssistant) -> dict:
    lock = _state(hass).setdefault("theme_lock", asyncio.Lock())
    async with lock:
        return await _sync_theme_locked(hass)


async def _sync_theme_locked(hass):
    settings = _settings(hass)
    studio = settings["theme_studio"]
    path = Path(hass.config.path("themes", FILENAME))
    if studio["profiles"] or await hass.async_add_executor_job(path.exists):
        try:
            old, changed = await hass.async_add_executor_job(generate, path, studio)
            if changed:
                try:
                    await hass.services.async_call("frontend", "reload_themes", {}, blocking=True)
                except Exception:
                    await hass.async_add_executor_job(restore, path, old)
                    try:
                        await hass.services.async_call("frontend", "reload_themes", {}, blocking=True)
                    except Exception:
                        _LOGGER.exception("EXLIMEN rollback reload failed")
                    raise
        except Exception as err:
            return {"status":"error", "message":str(err)}
    if settings["color_source"] != "global":
        return {"status": "skipped", "message": "User/mixed mode"}
    colors = tuple(settings[k].lower() for k in ("background_color", "accent_color", "text_color"))
    profiles = {
        ("#091827", "#00d5df", "#f5f7fa"): "EXLIMEN Ocean",
        ("#101215", "#ff7100", "#f5f5f5"): "EXLIMEN Fire",
        ("#f2f5f7", "#008c85", "#102438"): "EXLIMEN Light",
    }
    name = theme_name(studio["active"]) if studio["active"] else profiles.get(colors)
    if not name:
        return {"status": "skipped", "message": "Custom HEX: no matching HA theme"}
    try:
        await hass.services.async_call("frontend", "set_theme", {"name": name, "name_dark": name}, blocking=True)
    except Exception as err:
        _LOGGER.warning("EXLIMEN theme synchronization failed: %s", err)
        return {"status": "error", "message": str(err)}
    return {"status": "requested", "message": name}


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/sync_theme"})
@websocket_api.async_response
async def ws_sync_theme(hass, connection, msg):
    async with _mutation_lock(hass):
        if _entry(hass) is None:
            connection.send_error(msg["id"], "not_loaded", "Branding not loaded")
            return
        connection.send_result(msg["id"], await _sync_theme(hass))


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/menu_policy"})
@callback
def ws_menu_policy(hass, connection, msg):
    user = connection.user
    s = _settings(hass)
    profile = s["menu_users"].get(user.id)
    enabled = bool(_entry(hass) is not None and s["menu_enabled"] and profile and not user.is_admin and not user.is_owner)
    connection.send_result(msg["id"], {"enabled": enabled, "rules": s["menu_rules"].get(profile, {}) if enabled else {}, "details": s["menu_details"].get(profile, {}) if enabled else {}})


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/menu_users"})
@websocket_api.async_response
async def ws_menu_users(hass, connection, msg):
    users = await hass.auth.async_get_users()
    connection.send_result(msg["id"], [{"id": u.id, "name": u.name, "admin": u.is_admin or u.is_owner} for u in users if u.is_active and not u.system_generated])


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/support"})
@callback
def ws_support(hass, connection, msg):
    s = _settings(hass)
    enabled = _entry(hass) is not None and s.get("support_enabled") is True
    keys = ("company", "phone", "email", "website", "hours", "installation", "note")
    result = {k: str(s.get("support_" + k) or "")[:1000] for k in keys} if enabled else {}
    result.update(enabled=enabled, name=s.get("name") or "EXLIMEN Control", version="1.0.1")
    connection.send_result(msg["id"], result)


# --------------------------------------------------------------------------- websocket API (admin)
def _diagnostic_files(folder, generated):
    # Do not expose paths, names of users, settings, log content or secrets.
    images = {}
    for kind in KINDS:
        try:
            path = _find_file(folder, kind)
            if path is None:
                images[kind] = "not_uploaded"
            elif path.stat().st_size > MAX_UPLOAD:
                images[kind] = "invalid"
            else:
                images[kind] = "ok" if validated_raster(path.read_bytes()) else "invalid"
        except OSError:
            images[kind] = "unreadable"
    try:
        theme_file = "present" if generated.is_file() else "absent"
    except OSError:
        theme_file = "unreadable"
    return {"images": images, "generated_theme_file": theme_file}


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/diagnostics"})
@websocket_api.async_response
async def ws_diagnostics(hass, connection, msg):
    async with _mutation_lock(hass):
        entry = _entry(hass)
        if entry is None:
            connection.send_error(msg["id"], "not_loaded", "Branding not loaded")
            return
        from importlib.metadata import version, PackageNotFoundError
        try:
            core = await hass.async_add_executor_job(version, "homeassistant")
        except PackageNotFoundError:
            core = "unknown"
        settings_ok = True
        try:
            clean_settings(dict(entry.data))
        except (ValueError, TypeError, RecursionError):
            settings_ok = False
        files = await hass.async_add_executor_job(
            _diagnostic_files, _files_dir(hass), Path(hass.config.path("themes", FILENAME)))
        st = _state(hass)
        report = {
            "branding_version": "1.0.1", "core_version": core, "domain": DOMAIN,
            "compatibility": "reference_core" if core == "2026.11.3" else "requires_local_test",
            "settings_valid": settings_ok,
            "legacy_conflict": legacy_active(hass),
            "page_hooks_count": len(st.get("hooks", [])),
            "admin_panel_registered": PANEL_PATH in st.get("registered_panels", []),
            "support_panel_registered": "exlimen-support" in st.get("registered_panels", []),
            "reload_themes_service": hass.services.has_service("frontend", "reload_themes"),
            "set_theme_service": hass.services.has_service("frontend", "set_theme"),
            "custom_profiles_count": len(_settings(hass)["theme_studio"]["profiles"]),
            **files,
        }
        connection.send_result(msg["id"], report)


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/get"})
@callback
def ws_get(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict) -> None:
    entry = _entry(hass)
    if entry is None:
        connection.send_error(msg["id"], "not_loaded", "Custom Branding is not set up")
        return
    effective = _settings(hass)
    settings = {k: effective[k] for k in entry.data if k in DEFAULTS}
    connection.send_result(msg["id"], {"settings": settings, "defaults": dict(DEFAULTS), "kinds": list(KINDS)})


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/save", vol.Required("settings"): dict})
@websocket_api.async_response
async def ws_save(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict) -> None:
    async with _mutation_lock(hass):
        entry = _entry(hass)
        if entry is None:
            connection.send_error(msg["id"], "not_loaded", "Custom Branding is not set up")
            return
        try:
            if len(json.dumps(msg["settings"])) > SETTINGS_LIMIT:
                raise ValueError("Settings too large")
            clean = clean_settings(msg["settings"])
        except (ValueError, TypeError, RecursionError) as err:
            connection.send_error(msg["id"], "invalid_settings", str(err))
            return
        hass.config_entries.async_update_entry(entry, data=clean)
        connection.send_result(msg["id"], {"settings": clean, "version": _settings(hass)["version"], "theme_sync": await _sync_theme(hass)})


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/reset"})
@websocket_api.async_response
async def ws_reset(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict) -> None:
    async with _mutation_lock(hass):
        entry = _entry(hass)
        if entry is None:
            connection.send_error(msg["id"], "not_loaded", "Custom Branding is not set up")
            return
        try:
            await hass.async_add_executor_job(_restore_images, _files_dir(hass), {})
        except OSError:
            _LOGGER.exception("EXLIMEN reset failed")
            connection.send_error(msg["id"], "reset_failed", "Could not reset images")
            return
        if _entry(hass) is not entry:
            connection.send_error(msg["id"], "not_loaded", "Branding not loaded")
            return
        hass.config_entries.async_update_entry(entry, data={})
        await _sync_theme(hass)
        connection.send_result(msg["id"], {"settings": {}})


# Portable backup format. Only known settings and fixed image kinds are accepted.


def _export_package(folder, settings, local):
    # Image references are rebuilt from packaged files on import.
    settings = clean_settings({k: v for k, v in settings.items() if k not in KINDS})
    images = {}
    total = 0
    for kind in KINDS:
        settings.pop(kind, None)
        path = _find_file(folder, kind)
        if path is not None:
            if path.stat().st_size > BACKUP_LIMIT - total:
                raise ValueError("Images exceed the 4 MiB package limit")
            data = path.read_bytes()
            total += len(data)
            if total > BACKUP_LIMIT or not validated_raster(data):
                raise ValueError("Invalid image or package size")
            images[kind] = base64.b64encode(data).decode("ascii")
    if not local:
        for key in ("menu_users", "menu_enabled", "support_installation", "support_note"):
            settings.pop(key, None)
    return {"format": "exlimen-branding", "schema": 1, "scope": "local" if local else "portable", "settings": settings, "images": images}


def _validate_package(package):
    if not isinstance(package, dict) or set(package) != {"format", "schema", "scope", "settings", "images"}:
        raise ValueError("Invalid package fields")
    if package.get("format") != "exlimen-branding" or type(package.get("schema")) is not int or package["schema"] != 1:
        raise ValueError("Unsupported backup format")
    scope = package.get("scope")
    raw, images = package.get("settings"), package.get("images")
    if scope not in ("local", "portable") or not isinstance(raw, dict) or not isinstance(images, dict):
        raise ValueError("Invalid package structure")
    if set(images) - set(KINDS) or set(raw) - set(DEFAULTS):
        raise ValueError("Unknown package fields")
    try:
        size = len(json.dumps(raw))
    except (TypeError, RecursionError) as err:
        raise ValueError("Invalid settings structure") from err
    if size > 500000:
        raise ValueError("Settings too large")
    for key, value in raw.items():
        if key in KINDS:
            continue
        default = DEFAULTS[key]
        if isinstance(default, bool) and type(value) is not bool:
            raise ValueError("Invalid boolean setting: " + key)
        if isinstance(default, dict) and not isinstance(value, dict):
            raise ValueError("Invalid mapping: " + key)
        if not isinstance(default, (bool, dict)) and value is not None and (not isinstance(value, str) or len(value) > 2000):
            raise ValueError("Invalid text setting: " + key)
    settings = clean_settings({k:v for k,v in raw.items() if k not in KINDS})
    # Normalize validated values, without persisting the computed version hash.
    settings = {k:v for k,v in normalize(settings).items() if k in DEFAULTS and k not in KINDS}
    decoded = {}
    total = 0
    for kind, encoded in images.items():
        if not isinstance(encoded, str) or len(encoded) > ((BACKUP_LIMIT + 2) // 3) * 4:
            raise ValueError("Image too large")
        try:
            data = base64.b64decode(encoded, validate=True)
        except (ValueError, binascii.Error) as err:
            raise ValueError("Invalid image encoding") from err
        total += len(data)
        ext = validated_raster(data)
        if not ext or total > BACKUP_LIMIT:
            raise ValueError("Invalid image or package size")
        decoded[kind] = (ext, data)
    return scope, settings, decoded


def _restore_images(folder, decoded):
    # Keep prior files in memory for rollback on ordinary filesystem errors.
    old = {p.name: p.read_bytes() for kind in KINDS for ext in _EXT_TYPE
           if (p := folder / f"{kind}.{ext}").is_file() and not p.is_symlink()}
    try:
        _delete_files(folder)
        for kind, (ext, data) in decoded.items():
            _save_file(folder, kind, ext, data)
    except OSError:
        _delete_files(folder)
        folder.mkdir(parents=True, exist_ok=True)
        for name, data in old.items():
            atomic_write(folder / name, data)
        raise


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/export", vol.Optional("local", default=False): bool})
@websocket_api.async_response
async def ws_export(hass, connection, msg):
    async with _mutation_lock(hass):
        if _entry(hass) is None:
            connection.send_error(msg["id"], "not_loaded", "Branding not loaded")
            return
        try:
            package = await hass.async_add_executor_job(_export_package, _files_dir(hass), dict(_entry(hass).data), msg["local"])
            connection.send_result(msg["id"], package)
        except (ValueError, OSError) as err:
            connection.send_error(msg["id"], "backup_failed", str(err))


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/import", vol.Required("package"): dict})
@websocket_api.async_response
async def ws_import(hass, connection, msg):
    async with _mutation_lock(hass):
        entry = _entry(hass)
        if entry is None:
            connection.send_error(msg["id"], "not_loaded", "Branding not loaded")
            return
        try:
            scope, settings, decoded = await hass.async_add_executor_job(_validate_package, msg["package"])
            if scope == "portable":
                for key in ("menu_users", "menu_enabled", "support_installation", "support_note"):
                    settings[key] = _settings(hass)[key]
            else:
                users = await hass.auth.async_get_users()
                allowed = {u.id for u in users if u.is_active and not u.is_admin and not u.is_owner and not u.system_generated}
                settings["menu_users"] = {k:v for k,v in settings["menu_users"].items() if k in allowed}
            for kind, (ext, data) in decoded.items():
                settings[kind] = f"{BASE_URL}/files/{kind}?v={hashlib.sha1(data).hexdigest()[:8]}"
            clean = clean_settings(settings)
            if _entry(hass) is not entry:
                connection.send_error(msg["id"], "not_loaded", "Branding not loaded")
                return
            await hass.async_add_executor_job(_restore_images, _files_dir(hass), decoded)
            if _entry(hass) is not entry:
                connection.send_error(msg["id"], "not_loaded", "Branding not loaded")
                return
            hass.config_entries.async_update_entry(entry, data=clean)
            connection.send_result(msg["id"], {"settings": dict(entry.data), "theme_sync": await _sync_theme(hass)})
        except (ValueError, OSError) as err:
            connection.send_error(msg["id"], "restore_failed", str(err))


# --------------------------------------------------------------------------- page hooks
def _wrap(hass: HomeAssistant, orig):
    """Wrap a route handler so its HTML response gets the branding; fall back to the original on any problem."""
    cache: dict[tuple[str, str], bytes] = {}  # branded static pages, per settings version

    async def handler(request, *args, **kwargs):
        resp = await orig(request, *args, **kwargs)
        try:
            if request.method != "GET" or resp.status != 200 or resp.prepared or _entry(hass) is None:
                return resp
            settings = _settings(hass)
            if isinstance(resp, web.FileResponse):
                path = getattr(resp, "_path", None)  # FileResponse has no content type until it is prepared
                if path is None or not str(path).lower().endswith(".html"):
                    return resp
                key = (str(path), settings["version"])
                if key not in cache:
                    body = await hass.async_add_executor_job(path.read_bytes)  # never block the event loop
                    cache.clear()
                    cache[key] = rewrite_html(body, settings)
                # Preserve security headers, cookies and other metadata. Entity validators
                # are no longer valid for the rewritten representation.
                headers = resp.headers.copy()
                for name in ("Content-Type", "Content-Length", "Content-Encoding", "Content-Range", "Accept-Ranges", "ETag", "Last-Modified", "Digest", "Content-MD5"):
                    headers.popall(name, None)
                headers["Cache-Control"] = "no-store"
                branded = web.Response(body=cache[key], status=resp.status, reason=resp.reason,
                                       content_type="text/html", charset="utf-8", headers=headers)
                # aiohttp can store cookies outside the header mapping until prepare().
                for name, morsel in resp.cookies.items():
                    branded.cookies[name] = morsel
                return branded
            if "text/html" not in (getattr(resp, "content_type", "") or ""):
                return resp
            body = getattr(resp, "body", None)
            if isinstance(body, (bytes, bytearray)):
                new = rewrite_html(bytes(body), settings)
                if new != body:
                    resp.body = new
                    for name in ("Content-Length", "ETag", "Last-Modified", "Digest", "Content-MD5"):
                        resp.headers.popall(name, None)
                    resp.headers["Cache-Control"] = "no-store"
        except Exception:  # never break the original page
            _LOGGER.exception("exlimen_branding: could not brand the page, serving the original")
        return resp

    return handler


def _install_hooks(hass: HomeAssistant) -> None:
    """The server freezes its middleware list very early, so the existing routes are wrapped instead."""
    st = _state(hass)
    if st["hooks"]:
        return
    found = {"index": False, "login": False}
    try:
        for res in hass.http.app.router.resources():
            if type(res).__name__ == "IndexView":  # main page; its route is created once and cached
                routes, key = [res._route], "index"
            elif getattr(res, "canonical", None) == "/auth/authorize":  # login page (a static file route)
                routes, key = list(res), "login"
            else:
                continue
            for route in routes:
                orig = route._handler
                wrapper = _wrap(hass, orig)
                route._handler = wrapper
                st["hooks"].append((route, orig, wrapper))
            found[key] = True
    except Exception:
        # Roll back a partially installed hook set rather than leaving ambiguous ownership.
        _remove_hooks(hass)
        found = {"index": False, "login": False}
        _LOGGER.exception("exlimen_branding: could not hook into the web server")
    if not all(found.values()):
        _LOGGER.warning(
            "exlimen_branding: some pages could not be branded (main page: %s, login page: %s). "
            "This Home Assistant version may have changed; please open an issue with your version.",
            found["index"], found["login"],
        )
    else:
        _LOGGER.info("exlimen_branding active (main page and login page)")


def _remove_hooks(hass):
    st = _state(hass)
    for route, orig, wrapper in reversed(st["hooks"]):
        if route._handler is wrapper:
            route._handler = orig
        else:
            _LOGGER.warning("EXLIMEN did not overwrite a newer route handler")
    st["hooks"] = []


# --------------------------------------------------------------------------- setup
from .migration import legacy_active

async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    if legacy_active(hass) or "custom_branding" in config:
        _LOGGER.error("Disable legacy custom_branding, remove its YAML block if present, and restart HA")
        return False
    st = _state(hass)
    st["yaml"] = config.get(DOMAIN)

    hass.http.register_view(_DynamicAsset(hass, f"{BASE_URL}/branding.css", "exlimen_branding:css", build_css, "text/css"))
    hass.http.register_view(_DynamicAsset(hass, f"{BASE_URL}/branding.js", "exlimen_branding:js", build_js, "text/javascript"))
    hass.http.register_view(
        _DynamicAsset(hass, f"{BASE_URL}/manifest.json", "exlimen_branding:manifest",
                      lambda s: json.dumps(build_manifest(s)), "application/manifest+json")
    )
    hass.http.register_view(_PanelJs(hass))
    hass.http.register_view(_Files(hass))
    hass.http.register_view(_Upload(hass))
    websocket_api.async_register_command(hass, ws_export)
    websocket_api.async_register_command(hass, ws_import)
    websocket_api.async_register_command(hass, ws_support)
    websocket_api.async_register_command(hass, ws_menu_policy)
    websocket_api.async_register_command(hass, ws_menu_users)
    websocket_api.async_register_command(hass, ws_diagnostics)
    websocket_api.async_register_command(hass, ws_get)
    websocket_api.async_register_command(hass, ws_save)
    websocket_api.async_register_command(hass, ws_sync_theme)
    websocket_api.async_register_command(hass, ws_reset)

    # Version 1.x was configured in YAML: import it once into the UI settings.
    if st["yaml"] is not None and not hass.config_entries.async_entries(DOMAIN):
        hass.async_create_task(
            hass.config_entries.flow.async_init(DOMAIN, context={"source": SOURCE_IMPORT}, data=dict(st["yaml"]))
        )
    return True


def _remove_registered_panels(hass):
    st = _state(hass)
    for path in reversed(st.get("registered_panels", [])):
        try:
            frontend.async_remove_panel(hass, path)
        except Exception:
            _LOGGER.exception("EXLIMEN could not unregister owned panel %s", path)
    st["registered_panels"] = []


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    if legacy_active(hass):
        _LOGGER.error("Disable legacy custom_branding and restart HA before enabling EXLIMEN Branding")
        return False
    st = _state(hass)
    if st["entry"] is not None:
        _LOGGER.error("EXLIMEN Branding already active; restart HA before retrying setup")
        return False
    st["entry"] = entry
    st["registered_panels"] = []
    try:
        _install_hooks(hass)
        await panel_custom.async_register_panel(
            hass,
            frontend_url_path=PANEL_PATH,
            webcomponent_name="exlimen-branding-panel",
            sidebar_title="EXLIMEN Branding",
            sidebar_icon="mdi:palette-outline",
            module_url=f"{BASE_URL}/panel.js?v=100",
            require_admin=True,
            config={},
        )
        st["registered_panels"].append(PANEL_PATH)
        await panel_custom.async_register_panel(
            hass, frontend_url_path="exlimen-support",
            webcomponent_name="exlimen-support-panel",
            sidebar_title="Pomoc techniczna", sidebar_icon="mdi:headset",
            module_url=f"{BASE_URL}/panel.js?v=100", require_admin=False, config={},
        )
        st["registered_panels"].append("exlimen-support")
        async def sync_at_start(_hass):
            async with _mutation_lock(hass):
                if _entry(hass) is entry:
                    await _sync_theme(hass)
        entry.async_on_unload(async_at_start(hass, sync_at_start))
    except Exception:
        _LOGGER.exception("EXLIMEN setup failed; removing owned hooks and panels")
        st["entry"] = None
        _remove_hooks(hass)
        _remove_registered_panels(hass)
        return False
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    st = _state(hass)
    async with _mutation_lock(hass):
        _remove_hooks(hass)
        st["entry"] = None
        _remove_registered_panels(hass)
    return True


async def async_remove_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Delete the uploaded images when the integration is removed."""
    await hass.async_add_executor_job(_delete_files, _files_dir(hass))
