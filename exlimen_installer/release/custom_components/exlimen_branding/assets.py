"""Pure helpers for Custom Branding (no Home Assistant imports, so they can be tested anywhere).

Builds the CSS, JavaScript and PWA manifest from the user's settings, and rewrites the HTML of the
login page and of the main page so they carry the custom name, logo and colors.
"""
from __future__ import annotations

import hashlib
from urllib.parse import quote, unquote, urlsplit
import html
import json
import re

MARK = b"<!--exlimen_branding-->"
BASE_URL = "/exlimen_branding"

_PATH = re.compile(r"^[\w./%:@+~=&?\-]+$")
_HEX = re.compile(r"^#[0-9a-fA-F]{6}$")


def safe_image_url(value, kind):
    """Only same-origin branding files or explicitly configured local static images."""
    if not isinstance(value, str) or len(value) > 512 or not _PATH.fullmatch(value.strip()):
        return None
    value = value.strip()
    if not value.startswith("/") or value.startswith("//"):
        return None
    try:
        url = urlsplit(value)
        path = unquote(url.path, errors="strict")
    except (ValueError, UnicodeError):
        return None
    if url.scheme or url.netloc or url.fragment or not re.fullmatch(r"/[\w ./~-]+", path):
        return None
    if any(part in ("", ".", "..") for part in path[1:].split("/")):
        return None
    if url.query and not re.fullmatch(r"v=[a-zA-Z0-9_-]{1,80}", url.query):
        return None
    if path == f"{BASE_URL}/files/{kind}" and url.path == path:
        return value
    if path.startswith("/local/") and path.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".svg", ".ico")):
        return value
    return None


def safe_footer_value(kind, value):
    if not isinstance(value, str):
        return None
    value = value.strip()
    if kind == "whatsapp" and re.fullmatch(r"\+?[0-9 ()-]{3,30}", value):
        digits = re.sub(r"\D", "", value)
        return digits if 7 <= len(digits) <= 15 else None
    if kind == "instagram":
        if value.lower().startswith(("http://", "https://")):
            try:
                url = urlsplit(value)
                if url.netloc.lower() not in ("instagram.com", "www.instagram.com") or url.query or url.fragment:
                    return None
                value = url.path.strip("/")
            except ValueError:
                return None
        value = value.removeprefix("@")
        return value if re.fullmatch(r"[a-zA-Z0-9._]{1,30}", value) and value not in (".", "..") else None
    return None


from .theme_studio import clean_studio, luminance
from .image_safety import validated_raster

DEFAULTS = {
    "theme_studio": {},
    "support_enabled": False,
    "support_company": "EXLIMEN",
    "support_phone": "",
    "support_email": "",
    "support_website": "",
    "support_hours": "",
    "support_installation": "",
    "support_note": "",
    "color_source": "user",
    "menu_enabled": False,
    "menu_rules": {},
    "menu_details": {},
    "menu_users": {},
    "dynamic_logo": False,
    "dynamic_favicon": False,
    "sidebar_logo_width": "185",
    "login_logo_width": "380",
    "loading_logo_width": "440",
    "loading_duration": "3",
    "name": None,
    "short_name": None,
    "logo": None,
    "icon": None,
    "icon_maskable": None,
    "background_color": "#04060a",
    "accent_color": "#00d9ff",
    "text_color": "#eef7ff",
    "loading_text": "Loading",
    "welcome_text": None,
    "footer_link": None,
    "footer_link_value": None,
    "hide_ha_logo": True,
    "hide_open_home_foundation": True,
    "sidebar_title": True,
    "tab_title": True,
}


ALLOWED_KEYS = tuple(DEFAULTS)
MAX_UPLOAD = 4 * 1024 * 1024


def clean_menu(key, value):
    if not isinstance(value, dict):
        return {}
    if key == "menu_users":
        return {k: v for k, v in list(value.items())[:200] if isinstance(k, str) and re.fullmatch(r"[a-zA-Z0-9_-]{1,80}", k) and v in ("client", "tablet")}
    if key == "menu_details":
        result = {}
        for profile in ("client", "tablet"):
            entries = value.get(profile, {})
            if not isinstance(entries, dict):
                continue
            result[profile] = {}
            for path, item in list(entries.items())[:300]:
                if not isinstance(path, str) or not re.fullmatch(r"/[a-zA-Z0-9_/-]{1,150}", path) or not isinstance(item, dict):
                    continue
                clean = {}
                if isinstance(item.get("name"), str):
                    clean["name"] = item["name"].strip()[:80]
                if isinstance(item.get("icon"), str) and re.fullmatch(r"mdi:[a-z0-9-]{1,80}", item["icon"]):
                    clean["icon"] = item["icon"]
                if type(item.get("order")) is int:
                    clean["order"] = max(0, min(300, item["order"]))
                result[profile][path] = clean
        return result
    result = {}
    for profile in ("client", "tablet"):
        rules = value.get(profile, {})
        if not isinstance(rules, dict):
            continue
        result[profile] = {k: v for k, v in list(rules.items())[:300] if isinstance(k, str) and re.fullmatch(r"/[a-zA-Z0-9_/-]{1,150}", k) and isinstance(v, bool)}
    return result


def clean_settings(raw: dict | None, defaults: dict = DEFAULTS) -> dict:
    """Keep only known keys with sane types (used before storing settings coming from the UI or YAML)."""
    out = {}
    for key in ALLOWED_KEYS:
        if raw is None or key not in raw or raw[key] is None or (raw[key] == "" and key != "loading_text"):
            continue
        value = raw[key]
        if key == "theme_studio":
            out[key] = clean_studio(value)
        elif key in ("menu_rules", "menu_users", "menu_details"):
            out[key] = clean_menu(key, value)
        elif key.startswith("support_") and key != "support_enabled":
            if isinstance(value, str):
                out[key] = value.strip()[:(1000 if key == "support_note" else 200)]
        elif isinstance(defaults.get(key), bool):
            if type(value) is not bool:
                raise ValueError("Invalid boolean setting: " + key)
            out[key] = value
        elif key in ("logo", "icon", "icon_maskable"):
            url = safe_image_url(value, key)
            if url is None:
                raise ValueError("Only local image URLs are allowed: " + key)
            out[key] = url
        elif key in ("background_color", "accent_color", "text_color"):
            if not isinstance(value, str) or not _HEX.fullmatch(value.strip()):
                raise ValueError("Invalid HEX color: " + key)
            out[key] = value.strip()
        elif key == "color_source":
            if value not in ("user", "global", "mixed"):
                raise ValueError("Invalid color source")
            out[key] = value
        elif key == "loading_duration":
            if not isinstance(value, str) or not re.fullmatch(r"[0-9]{1,2}(?:\\.[05])?", value):
                raise ValueError("Invalid loading duration")
            out[key] = str(min(10, float(value)))
        elif key in ("login_logo_width", "loading_logo_width", "sidebar_logo_width"):
            if type(value) not in (str, int) or not re.fullmatch(r"[0-9]{1,4}", str(value)):
                raise ValueError("Invalid logo size: " + key)
            low, high = (90, 210) if key == "sidebar_logo_width" else (120, 700)
            out[key] = str(max(low, min(high, int(value))))
        else:
            if not isinstance(value, str):
                raise ValueError("Invalid text setting: " + key)
            out[key] = value.strip()[:60]
    if out.get("footer_link") in ("whatsapp", "instagram") and out.get("footer_link_value"):
        footer = safe_footer_value(out["footer_link"], out["footer_link_value"])
        if footer is None:
            raise ValueError("Invalid support link (WhatsApp or Instagram)")
        out["footer_link_value"] = footer
    studio = out.get("theme_studio", {})
    if studio.get("active"):
        p = studio["profiles"][studio["active"]]
        out.update(background_color=p["background"], accent_color=p["accent"], text_color=p["text"])
    return out


def detect_image(data: bytes) -> str | None:
    """Compatibility alias for bounded raster validation."""
    return validated_raster(data)


def normalize(cfg: dict | None) -> dict:
    """Return clean settings (invalid colors/paths fall back to defaults) plus a short `version` hash."""
    s = dict(DEFAULTS)
    for key, value in (cfg or {}).items():
        if key in s and value is not None:
            if type(DEFAULTS[key]) is bool and type(value) is not bool:
                continue
            s[key] = value
    for key in ("background_color", "accent_color", "text_color"):
        if not isinstance(s[key], str) or not _HEX.fullmatch(s[key].strip()):
            s[key] = DEFAULTS[key]
        s[key] = s[key].strip()
    for key in ("logo", "icon", "icon_maskable"):
        s[key] = safe_image_url(s[key], key)
    for key in ("name", "short_name", "loading_text", "welcome_text", "footer_link_value"):
        if s[key] is not None:
            text = str(s[key]).strip()[:60]
            s[key] = text if key == "loading_text" else text or None
    if s["footer_link"] not in ("hide", "whatsapp", "instagram"):
        s["footer_link"] = None
    s["footer_link_value"] = safe_footer_value(s["footer_link"], s["footer_link_value"])
    if s["name"] and not s["short_name"]:
        s["short_name"] = s["name"][:20]
    for key, default in (("login_logo_width", 380), ("loading_logo_width", 440)):
        try:
            s[key] = str(max(120, min(700, int(s[key]))))
        except (ValueError, TypeError, OverflowError):
            s[key] = str(default)
    try:
        s["sidebar_logo_width"] = str(max(90, min(210, int(s["sidebar_logo_width"]))))
    except (ValueError, TypeError, OverflowError):
        s["sidebar_logo_width"] = "185"
    try:
        s["loading_duration"] = str(max(0, min(10, float(s["loading_duration"]))))
    except (ValueError, TypeError, OverflowError):
        s["loading_duration"] = "3"
    if s["color_source"] not in ("user", "global", "mixed"):
        s["color_source"] = "user"
    for key in ("menu_rules", "menu_users", "menu_details"):
        s[key] = clean_menu(key, s[key])
    try:
        s["theme_studio"] = clean_studio(s["theme_studio"])
    except ValueError:
        s["theme_studio"] = clean_studio({})
    # Public cache identifier must not be a fingerprint of private menu assignments,
    # support details, or saved (inactive) theme profiles.
    public = {k: v for k, v in s.items() if not k.startswith(("menu_", "support_")) and k != "theme_studio"}
    s["version"] = hashlib.sha256(("exlimen-101|" + json.dumps(public, sort_keys=True, default=str)).encode()).hexdigest()[:16]
    return s


def logo_url(s):
    if not s.get("dynamic_logo"):
        return s.get("logo")
    tx = html.escape(s["text_color"], quote=True)
    ac = html.escape(s["accent_color"], quote=True)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 110"><path d="M22 20H51L115 91H86Z" fill="{tx}"/><path d="M91 15L128 7L52 92L13 103Z" fill="{ac}"/><path d="M140 20V92" stroke="{ac}" stroke-width="2"/><text x="155" y="58" font-family="Arial,sans-serif" font-size="42" font-weight="800" fill="{tx}">E<tspan fill="{ac}">X</tspan>LIMEN</text><text x="157" y="85" font-family="Arial,sans-serif" font-size="19" letter-spacing="7" fill="{tx}">CONTROL</text></svg>'
    return "data:image/svg+xml," + quote(svg, safe="")


# --------------------------------------------------------------------------- CSS
_CSS = """/* Custom Branding: loading screen and login page */
body:has(ha-authorize),body:has(#ha-launch-screen){background:radial-gradient(75vw 60vh at 50% 18%,color-mix(in srgb,__AC__ 20%,transparent),transparent 70%),radial-gradient(60vw 50vh at 85% 95%,color-mix(in srgb,__AC__ 10%,transparent),transparent 70%),__BG__ !important}
html:has(ha-authorize),html:has(#ha-launch-screen){background:__BG__ !important}
ha-authorize{--primary-color:__AC__;--mdc-theme-primary:__AC__;--mdc-text-field-ink-color:__TX__;--primary-text-color:__TX__;--secondary-text-color:color-mix(in srgb,__TX__ 62%,transparent);--card-background-color:color-mix(in srgb,__BG__ 94%,__TX__ 6%);--ha-card-background:color-mix(in srgb,__BG__ 94%,__TX__ 6%);--ha-card-border-color:color-mix(in srgb,__AC__ 35%,transparent);--divider-color:color-mix(in srgb,__AC__ 25%,transparent);--mdc-theme-on-primary:__BG__;--ha-card-box-shadow:0 0 30px color-mix(in srgb,__AC__ 14%,transparent)}
/* EXLIMEN: login contrast, scoped to the authorization page. */
ha-authorize {
  color: __TX__;
  color-scheme: __SCHEME__;
  --ha-color-form-background: __BG__;
  --ha-color-form-background-hover: color-mix(in srgb,__BG__ 85%,__TX__ 15%);
  --ha-color-form-background-disabled: color-mix(in srgb,__BG__ 90%,__TX__ 10%);
  --input-fill-color: __BG__;
  --input-ink-color: __TX__;
  --input-label-ink-color: color-mix(in srgb,__TX__ 80%,__BG__);
  --input-idle-line-color: color-mix(in srgb,__TX__ 40%,__BG__);
  --input-hover-line-color: __AC__;
  --mdc-text-field-fill-color: __BG__;
  --mdc-text-field-label-ink-color: color-mix(in srgb,__TX__ 80%,__BG__);
  --mdc-text-field-idle-line-color: color-mix(in srgb,__TX__ 40%,__BG__);
  --mdc-text-field-hover-line-color: __AC__;
  --mdc-theme-text-primary-on-background: __TX__;
  --mdc-theme-text-secondary-on-background: color-mix(in srgb,__TX__ 80%,__BG__);
  --mdc-checkbox-unchecked-color: color-mix(in srgb,__TX__ 80%,__BG__);
  --mdc-theme-on-surface: __TX__;
  --mdc-theme-text-icon-on-background: __TX__;
  --mdc-text-field-trailing-icon-color: color-mix(in srgb,__TX__ 80%,__BG__);
  --ha-color-text-tertiary: color-mix(in srgb,__TX__ 80%,__BG__);
  --ha-color-text-secondary: color-mix(in srgb,__TX__ 80%,__BG__);
  --mdc-select-ink-color: __TX__;
  --mdc-select-label-ink-color: __TX__;
  --mdc-select-dropdown-icon-color: __TX__;
  --ha-color-fill-primary-loud-resting: __AC__;
  --ha-color-fill-primary-loud-hover: color-mix(in srgb,__AC__ 85%,__TX__);
  --ha-color-fill-primary-loud-active: color-mix(in srgb,__AC__ 85%,__BG__);
  --ha-color-fill-primary-normal-resting: __AC__;
  --ha-color-fill-primary-normal-hover: color-mix(in srgb,__AC__ 85%,__TX__);
  --ha-color-fill-primary-normal-active: color-mix(in srgb,__AC__ 85%,__BG__);
  --ha-color-border-primary-loud: __AC__;
  --ha-color-on-primary-loud: #101215;
  --ha-color-on-primary-normal: #101215;
  --wa-color-brand-fill-loud: __AC__;
  --wa-color-brand-fill-normal: __AC__;
  --wa-color-brand-border-loud: __AC__;
  --wa-color-brand-on-loud: #101215;
  --wa-color-brand-on-normal: #101215;
  --wa-color-brand-border-normal: __AC__;
  --wa-color-brand-fill-loud-hover: color-mix(in srgb,__AC__ 85%,__TX__);
  --wa-form-control-background-color: __BG__;
  --wa-form-control-value-color: __TX__;
  --wa-form-control-placeholder-color: color-mix(in srgb,__TX__ 75%,__BG__);
}
/* EXLIMEN: authentication alerts must not inherit light form text on a pale background. */
ha-authorize ha-alert {
  color: __TX__ !important;
  --primary-text-color: __TX__;
  --primary-background-color: __BG__;
  background-color: __BG__ !important;
  border-radius: 6px;
}
ha-authorize ha-alert[alert-type="error"] {
  color: #651B1B !important;
  --primary-text-color: #651B1B;
  --secondary-text-color: #651B1B;
  --primary-background-color: #FFF4F4;
  --error-color: #B91C1C;
  background-color: #FFF4F4 !important;
  border: 1px solid #D99090;
}
body:has(ha-authorize) .content .footer,body:has(ha-authorize) .content .footer a{color:__TX__ !important}
#ha-launch-screen{background:radial-gradient(60vw 46vh at 50% 44%,color-mix(in srgb,__AC__ 18%,transparent),transparent 72%),__BG__ !important}
#cb-splash{position:absolute;inset:0;z-index:100;pointer-events:none;background:radial-gradient(60vw 46vh at 50% 44%,color-mix(in srgb,__AC__ 18%,transparent),transparent 72%),__BG__;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:38px}
#cb-splash img{width:min(64vw,__LOAD_WIDTH__px);height:auto;filter:drop-shadow(0 0 20px color-mix(in srgb,__AC__ 55%,transparent));animation:cbPulse 2.6s ease-in-out infinite}
#cb-splash .cb-ring{width:48px;height:48px;border-radius:50%;border:3px solid color-mix(in srgb,__AC__ 16%,transparent);border-top-color:__AC__;border-right-color:__AC__;box-shadow:0 0 18px color-mix(in srgb,__AC__ 50%,transparent);animation:cbSpin 1s linear infinite}
#cb-splash small{font:600 13px/1 Roboto,Arial,sans-serif;letter-spacing:.32em;text-transform:uppercase;color:__AC__;opacity:.85}
@keyframes cbSpin{to{transform:rotate(360deg)}}
@keyframes cbPulse{50%{opacity:.82;transform:scale(1.025)}}
"""


def build_css(s: dict) -> str:
    s = {**s, "logo": logo_url(s)}
    scheme = "light" if luminance(s["background_color"]) >= .3 else "dark"
    css = _CSS.replace("__SCHEME__", scheme).replace("__LOAD_WIDTH__", s["loading_logo_width"]).replace("__BG__", s["background_color"]).replace("__AC__", s["accent_color"]).replace("__TX__", s["text_color"])
    extra = []
    if s["hide_ha_logo"] and s["logo"]:
        extra.append("#ha-launch-screen .ha-lockup{display:none !important}")
    if s["hide_open_home_foundation"]:
        extra.append("#ha-launch-screen .ohf-logo,#ha-launch-screen-info-box{display:none !important}")
    if s["logo"]:
        extra.append(
            ".content .header img{content:url('%s');width:min(72vw,%spx) !important;height:auto !important;max-width:100%%;"
            "filter:drop-shadow(0 0 20px color-mix(in srgb,%s 55%%,transparent))}" % (s["logo"], s["login_logo_width"], s["accent_color"])
        )
        extra.append(".content .header{padding-top:6vh}")
    return css + "\n".join(extra) + "\n"


# --------------------------------------------------------------------------- JS
_JS = """/* Custom Branding: loading screen content, sidebar title and tab title */
(function () {
  var C = __CFG__;
  function splash() {
    var screen = document.getElementById("ha-launch-screen");
    if (!screen || document.getElementById("cb-splash") || (!C.logo && !C.loading_text)) return;
    var box = document.createElement("div");
    box.id = "cb-splash";
    if (C.logo) { var img = document.createElement("img"); img.src = C.logo; img.alt = C.name || ""; box.appendChild(img); }
    var ring = document.createElement("div"); ring.className = "cb-ring"; box.appendChild(ring);
    if (C.loading_text) { var t = document.createElement("small"); t.textContent = C.loading_text; box.appendChild(t); }
    var duration = Math.max(0, Math.min(10, Number(C.loading_duration) || 0));
    if (!duration) { screen.appendChild(box); return; }
    box.style.position = "fixed";
    box.style.zIndex = "2147483647";
    box.style.pointerEvents = "auto";
    document.body.appendChild(box);
    window.setTimeout(function () {
      if (screen.isConnected) {
        box.style.position = "";
        box.style.zIndex = "";
        box.style.pointerEvents = "";
        screen.appendChild(box);
      } else { box.remove(); }
    }, duration * 1000);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", splash); else splash();
  function find(root, selector) {
    if (!root || !root.querySelectorAll) return null;
    var hit = root.querySelector(selector); if (hit) return hit;
    for (var el of root.querySelectorAll("*")) { if (el.shadowRoot) { hit = find(el.shadowRoot, selector); if (hit) return hit; } }
    return null;
  }
  var menuPolicy = null, menuUser = null, menuPending = false, menuFetched = 0;
  var menuOriginal = new WeakMap();
  function decorateMenu(a, detail) {
    var item = a.querySelector('.item-text') || a.querySelector('[slot="headline"]') || a.querySelector('[slot="default"]');
    var icon = a.querySelector('ha-icon, ha-svg-icon');
    var original = menuOriginal.get(a);
    if (!original) { original = {order:a.style.order, item:item, text:item && item.textContent, icon:icon, iconValue:icon && icon.icon}; menuOriginal.set(a,original); }
    if (item && original.item !== item) {original.item=item;original.text=item.textContent;}
    if (icon && original.icon !== icon) {original.icon=icon;original.iconValue=icon.icon;}
    if (item && item.children.length===0) {var text=detail.name || original.text; if(item.textContent!==text)item.textContent=text;}
    if (icon && icon.tagName==='HA-ICON' && (detail.icon || original.iconValue)) {var v=detail.icon || original.iconValue;if(icon.icon!==v)icon.icon=v;}
    var order=Number.isInteger(detail.order)?String(detail.order+1):original.order;
    if(a.style.order!==order)a.style.order=order;
  }
  function applyMenu(app, root) {
    var hass = root.host.hass || app.hass;
    var user = hass && hass.user;
    if (!user || user.is_admin || user.is_owner || user.id !== menuUser) {
      root.querySelectorAll('[data-exlimen-menu-hidden]').forEach(function(n){n.removeAttribute('data-exlimen-menu-hidden');});
      root.querySelectorAll('[data-exlimen-menu-custom]').forEach(function(n){decorateMenu(n,{});n.removeAttribute('data-exlimen-menu-custom');});
      if (!user || user.is_admin || user.is_owner) return;
      menuUser = user.id; menuPolicy = null; menuFetched = 0;
    }
    if (!menuPending && Date.now()-menuFetched > 10000 && hass.callWS) {
      menuPending = true; menuFetched = Date.now();
      var uid = user.id;
      hass.callWS({type:'exlimen_branding/menu_policy'}).then(function(r){if(menuUser===uid) { menuPolicy=r; console.info("[EXLIMEN] Menu policy", r.enabled, Object.keys(r.rules || {}).length); }}).catch(function(e){menuPolicy=null; console.warn("[EXLIMEN] Menu policy unavailable", e);}).finally(function(){menuPending=false;});
    }
    if (!root.querySelector('#exlimen-menu-style')) {
      var style=document.createElement('style'); style.id='exlimen-menu-style';
      style.textContent='[data-exlimen-menu-hidden]{display:none !important}'; root.appendChild(style);
    }
    root.querySelectorAll('a[href], ha-list-item-button, ha-list-item, [id^="sidebar-panel-"]').forEach(function(a){
      var href = a.id && a.id.startsWith('sidebar-panel-') ? '/' + a.id.slice(14) : (a.getAttribute('href') || a.href);
      if (!href || typeof href !== 'string') return;
      var url; try {url=new URL(href,location.origin);} catch(e){return;}
      if(url.origin!==location.origin)return;
      var path=url.pathname.replace(/\\/$/,'') || '/';
      var hide=menuPolicy && menuPolicy.enabled && menuPolicy.rules && menuPolicy.rules[path]===false;
      // Preserve profile, notifications, and a way to navigate back to the main dashboard.
      if(['/','/profile','/lovelace','/exlimen-branding'].indexOf(path)>=0) hide=false;
      if(hide)a.setAttribute('data-exlimen-menu-hidden','');else a.removeAttribute('data-exlimen-menu-hidden');
      var detail=menuPolicy && menuPolicy.enabled && menuPolicy.details && menuPolicy.details[path];
      if(detail || a.hasAttribute('data-exlimen-menu-custom')) {decorateMenu(a,detail || {});if(detail)a.setAttribute('data-exlimen-menu-custom','');else a.removeAttribute('data-exlimen-menu-custom');}
    });
  }
  var lastIcon = "";
  if (C.tab_title && C.name) document.title = C.name;
  function brandApp() {
    var app = document.querySelector("home-assistant");
    if (!app) return;
    var sb = find(app.shadowRoot, "ha-sidebar");
    if (!sb || !sb.shadowRoot) return;
    var root = sb.shadowRoot;
    try { applyMenu(app, root); } catch(e) { console.warn("EXLIMEN menu", e); }
    var colors = getComputedStyle(sb);
    var ac = colors.getPropertyValue("--primary-color").trim() || C.accent_color;
    var tx = colors.getPropertyValue("--primary-text-color").trim() || C.text_color;
    var bg = colors.getPropertyValue("--primary-background-color").trim() || C.background_color;
    if (C.color_source !== "user") { ac=C.accent_color; tx=C.text_color; bg=C.background_color; }
    // Keep wordmark readable on the actual sidebar, even in mixed mode.
    var sidebarBg = colors.getPropertyValue("--sidebar-background-color").trim() || colors.getPropertyValue("--primary-background-color").trim();
    function luminance(value) {
      var canvas=document.createElement("canvas"); canvas.width=canvas.height=1;
      var ctx=canvas.getContext("2d"); ctx.fillStyle="#777777";ctx.fillStyle=value;ctx.fillRect(0,0,1,1);
      var a=ctx.getImageData(0,0,1,1).data;
      return [0,1,2].reduce(function(sum,i){var v=a[i]/255;return sum+[.2126,.7152,.0722][i]*(v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4));},0);
    }
    var logoTx=tx;
    if (sidebarBg) { var l=luminance(sidebarBg), t=luminance(tx); if ((Math.max(l,t)+.05)/(Math.min(l,t)+.05)<4.5) logoTx=l>.179?"#101215":"#F5F7FA"; }
    if (C.sidebar_title) {
      var old = root.querySelector("#exlimen-sidebar-logo");
      if (old) { var integrated = root.querySelector("#exlimen-integrated-logo"); if(integrated) integrated.remove(); }
      var title = root.querySelector(".menu .title");
      if (title && !old && !title.querySelector("#exlimen-integrated-logo")) {
        var span = document.createElement("span"); span.id = "exlimen-integrated-logo";
        span.style.cssText = "display:inline-flex;vertical-align:middle;align-items:center;width:100%;min-width:0;max-width:"+C.sidebar_logo_width+"px;height:45px";
        span.setAttribute("role","img"); span.setAttribute("aria-label",C.name || "EXLIMEN Control");
        if (!C.dynamic_logo && C.logo) {
          var im = document.createElement("img"); im.src=C.logo; im.style.cssText="max-width:100%;max-height:42px;object-fit:contain"; span.appendChild(im);
        } else {
          span.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 54" style="width:100%;height:auto"><path d="M8 8H23L59 44H44Z" fill="var(--primary-text-color)"/><path d="M45 8L65 3L24 45L4 50Z" fill="var(--primary-color)"/><path d="M72 6V48" stroke="var(--primary-color)"/><text x="82" y="28" font-family="Arial,sans-serif" font-size="24" font-weight="800" fill="var(--primary-text-color)">E<tspan fill="var(--primary-color)">X</tspan>LIMEN</text><text x="84" y="44" font-family="Arial,sans-serif" font-size="10" letter-spacing="4" fill="var(--secondary-text-color)">CONTROL</text></svg>';
        }
        title.style.fontSize="0"; title.style.display="flex"; title.style.alignItems="center"; title.style.overflow="hidden"; title.appendChild(span);
      }
    }
    var branded = root.querySelector("#exlimen-integrated-logo");
    if (branded) {
      branded.style.setProperty("--primary-color", ac);
      branded.style.setProperty("--primary-text-color", logoTx);
      branded.style.setProperty("--secondary-text-color", logoTx);
    }
    if (C.tab_title && C.name && document.title !== C.name) document.title=C.name;
    if (C.dynamic_favicon) {
      var key=ac+"|"+tx+"|"+bg;
      var current = document.getElementById("exlimen-integrated-icon");
      var competing = Array.from(document.head.querySelectorAll('link[rel~="icon"]')).some(function(n){return n!==current;});
      if (key !== lastIcon || !current || competing) {
        var icon=document.getElementById("exlimen-integrated-icon") || document.createElement("link");
        document.head.querySelectorAll('link[rel~="icon"]').forEach(function(n){if(n!==icon)n.remove();});
        icon.id="exlimen-integrated-icon"; icon.rel="icon"; icon.type="image/svg+xml";
        var svg=document.createElementNS("http://www.w3.org/2000/svg","svg"); svg.setAttribute("xmlns","http://www.w3.org/2000/svg"); svg.setAttribute("viewBox","0 0 64 64");
        [["rect",{width:64,height:64,rx:10,fill:bg}],["path",{d:"M10 12H23L54 50H41Z",fill:tx}],["path",{d:"M44 11L58 7L21 53L6 57Z",fill:ac}]].forEach(function(item){var n=document.createElementNS(svg.namespaceURI,item[0]);Object.keys(item[1]).forEach(function(k){n.setAttribute(k,item[1][k]);});svg.appendChild(n);});
        icon.href="data:image/svg+xml,"+encodeURIComponent(new XMLSerializer().serializeToString(svg)); document.head.appendChild(icon);lastIcon=key;
      }
    }
  }
  {
    var tick=function(){try{brandApp();}catch(e){console.warn("EXLIMEN branding",e);}};
    tick();
    var timer=setInterval(tick,1000);
    window.addEventListener("pagehide",function(e){if(!e.persisted)clearInterval(timer);});
  }
  if (C.welcome_text) {
    var KNOWN_WELCOME = ["Welcome Home!", "Bem-vindo ao lar!", "Witaj w domu!"];
    var fixWelcome = function (node) {
      if (node.nodeType === 3) {
        if (KNOWN_WELCOME.indexOf(node.nodeValue.trim()) !== -1) node.nodeValue = C.welcome_text;
        return;
      }
      var kids = node.childNodes || [];
      for (var i = 0; i < kids.length; i++) fixWelcome(kids[i]);
      if (node.shadowRoot) fixWelcome(node.shadowRoot);
    };
    var run = function () { try { if(document.querySelector("ha-authorize") || location.pathname === "/auth/authorize") fixWelcome(document.body); } catch (e) {} };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
    setInterval(run, 500);
  }
  if (C.footer_link) {
    var HELP_HREF = "https://www.home-assistant.io/docs/authentication/";
    var ICONS = {
      whatsapp: '<span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:50%;background:#25D366"><svg width="12" height="12" viewBox="0 0 24 24" fill="#fff"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38c1.45.79 3.08 1.21 4.79 1.21 5.46 0 9.91-4.45 9.91-9.91S17.5 2 12.04 2zm5.8 14.17c-.24.68-1.19 1.25-1.95 1.4-.52.1-1.2.19-3.49-.75-2.93-1.2-4.82-4.16-4.97-4.35-.14-.2-1.19-1.58-1.19-3.01s.75-2.13 1.02-2.42c.26-.29.57-.37.76-.37h.55c.18 0 .42-.07.65.5.24.58.82 2.01.89 2.16.07.14.11.31.02.5-.09.18-.14.3-.27.46-.14.17-.29.37-.41.5-.14.14-.28.3-.12.58.16.29.72 1.19 1.55 1.93 1.07.95 1.96 1.25 2.26 1.39.3.14.47.12.64-.07.18-.2.75-.87.95-1.17.2-.3.4-.25.67-.15.27.1 1.73.82 2.03.97.3.15.5.22.57.35.07.13.07.74-.17 1.42z"/></svg></span>',
      instagram: '<span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:50%;background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fdf497 5%,#fd5949 45%,#d6249f 60%,#285AEB 90%)"><svg width="12" height="12" viewBox="0 0 24 24" fill="#fff"><path d="M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.97.24 2.43.4.61.24 1.05.52 1.51.98.46.46.74.9.98 1.51.17.46.35 1.26.4 2.43.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.05 1.17-.24 1.97-.4 2.43-.24.61-.52 1.05-.98 1.51-.46.46-.9.74-1.51.98-.46.17-1.26.35-2.43.4-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-1.17-.05-1.97-.24-2.43-.4-.61-.24-1.05-.52-1.51-.98-.46-.46-.74-.9-.98-1.51-.17-.46-.35-1.26-.4-2.43-.06-1.27-.07-1.65-.07-4.85s.01-3.58.07-4.85c.05-1.17.24-1.97.4-2.43.24-.61.52-1.05.98-1.51.46-.46.9-.74 1.51-.98.46-.17 1.26-.35 2.43-.4 1.27-.06 1.65-.07 4.85-.07M12 0C8.74 0 8.33.01 7.05.07c-1.28.06-2.15.26-2.91.56-.79.31-1.46.72-2.13 1.39-.67.67-1.08 1.34-1.39 2.13-.3.76-.5 1.63-.56 2.91C.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.28.26 2.15.56 2.91.31.79.72 1.46 1.39 2.13.67.67 1.34 1.08 2.13 1.39.76.3 1.63.5 2.91.56 1.28.06 1.69.07 4.95.07s3.67-.01 4.95-.07c1.28-.06 2.15-.26 2.91-.56.79-.31 1.46-.72 2.13-1.39.67-.67 1.08-1.34 1.39-2.13.3-.76.5-1.63.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.28-.26-2.15-.56-2.91-.31-.79-.72-1.46-1.39-2.13-.67-.67-1.34-1.08-2.13-1.39-.76-.3-1.63-.5-2.91-.56C15.67.01 15.26 0 12 0zm0 5.84A6.16 6.16 0 1 0 12 18.16 6.16 6.16 0 0 0 12 5.84zm0 10.16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.41-10.4a1.44 1.44 0 1 1-2.88 0 1.44 1.44 0 0 1 2.88 0z"/></svg></span>'
    };
    var LABELS = { whatsapp: "WhatsApp", instagram: "Instagram" };
    var footerUrl = function () {
      var v = (C.footer_link_value || "").trim();
      if (!v) return null;
      if (C.footer_link === "whatsapp") { var d = v.replace(/\\D/g, ""); return d ? "https://wa.me/" + d : null; }
      if (C.footer_link === "instagram") { return /^[a-zA-Z0-9._]{1,30}$/.test(v) ? "https://instagram.com/" + encodeURIComponent(v) : null; }
      return null;
    };
    var fixFooter = function (node) {
      if (node.getAttribute && node.getAttribute("href") === HELP_HREF) {
        if (C.footer_link === "hide") { node.style.display = "none"; }
        else {
          var url = footerUrl();
          if (url) {
            node.setAttribute("href", url);
            node.setAttribute("target", "_blank");
            node.setAttribute("rel", "noopener noreferrer");
            node.innerHTML = ICONS[C.footer_link] + '<span style="margin-left:6px">' + LABELS[C.footer_link] + "</span>";
            node.style.display = "inline-flex";
            node.style.alignItems = "center";
          }
        }
        return;
      }
      var kids = node.children || [];
      for (var i = 0; i < kids.length; i++) fixFooter(kids[i]);
      if (node.shadowRoot) fixFooter(node.shadowRoot);
    };
    var runFooter = function () { try { if(document.querySelector("ha-authorize") || location.pathname === "/auth/authorize") fixFooter(document.body); } catch (e) {} };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", runFooter); else runFooter();
    setInterval(runFooter, 500);
  }
})();
"""


def build_js(s: dict) -> str:
    s = {**s, "logo": logo_url(s)}
    cfg = {
        k: s[k]
        for k in ("name", "logo", "loading_duration", "loading_text", "welcome_text", "sidebar_title", "tab_title", "footer_link", "footer_link_value", "dynamic_logo", "dynamic_favicon", "sidebar_logo_width", "accent_color", "text_color", "background_color", "color_source")
    }
    return _JS.replace("__CFG__", json.dumps(cfg, ensure_ascii=True), 1)


# --------------------------------------------------------------------------- manifest
def build_manifest(s: dict) -> dict:
    name = s["name"] or "Home Assistant"
    icons = []
    if s["icon"]:
        icons.append({"src": s["icon"], "sizes": "192x192", "type": "image/png", "purpose": "any"})
        icons.append({"src": s["icon"], "sizes": "512x512", "type": "image/png", "purpose": "any"})
    if s["icon_maskable"]:
        icons.append({"src": s["icon_maskable"], "sizes": "512x512", "type": "image/png", "purpose": "maskable"})
    man = {
        "id": "/",
        "name": name,
        "short_name": s["short_name"] or name[:20],
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": s["background_color"],
        "theme_color": s["background_color"],
        "lang": "en",
    }
    if icons:
        man["icons"] = icons
    return man


# --------------------------------------------------------------------------- HTML
def rewrite_html(body: bytes, s: dict) -> bytes:
    """Inject the branding into the login page and the main page. Anything else is returned unchanged."""
    if b"</head>" not in body or not (b"ha-launch-screen" in body or b"ha-authorize" in body):
        return body
    if MARK in body:
        return body
    s = {**s, "logo": logo_url(s)}
    v = s["version"]
    esc = lambda text: html.escape(text, quote=True).encode()  # noqa: E731
    subs: list[tuple[bytes, bytes]] = []
    if s["logo"]:
        subs.append((b'src="/static/icons/favicon-192x192.png" alt="Home Assistant"',
                     b'src="' + esc(s["logo"]) + b'" alt="' + esc(s["name"] or "") + b'"'))
    if s["name"]:
        subs += [
            (b"<title>Home Assistant</title>", b"<title>" + esc(s["name"]) + b"</title>"),
            (b'content="Home Assistant"', b'content="' + esc(s["name"]) + b'"'),
            (b'alt="Home Assistant"', b'alt="' + esc(s["name"]) + b'"'),
        ]
    if s["name"] or s["icon"]:
        subs.append((b'href="/manifest.json"', f'href="{BASE_URL}/manifest.json?v={v}"'.encode()))
    if s["icon"]:
        subs += [
            (b'href="/static/icons/favicon-apple-180x180.png"', b'href="' + esc(s["icon"]) + b'"'),
            (b'href="/static/icons/favicon.ico"', b'href="' + esc(s["icon"]) + b'"'),
        ]
    for old, new in subs:
        body = body.replace(old, new)
    body = re.sub(rb'(name="theme-color"\s+content=")[^"]*(")', b"\\g<1>" + s["background_color"].encode() + b"\\g<2>", body)
    tags = (
        MARK
        + f'<link rel="stylesheet" href="{BASE_URL}/branding.css?v={v}">'.encode()
        + f'<script defer src="{BASE_URL}/branding.js?v={v}"></script>'.encode()
    )
    return body.replace(b"</head>", tags + b"</head>", 1)
