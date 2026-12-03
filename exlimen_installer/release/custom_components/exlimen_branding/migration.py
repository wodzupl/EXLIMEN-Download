"""Prevent concurrent activation of the legacy integration."""
def legacy_active(hass):
    if any(entry.disabled_by is None for entry in hass.config_entries.async_entries("custom_branding")):
        return True
    state = hass.data.get("custom_branding")
    return isinstance(state, dict) and (state.get("entry") is not None or bool(state.get("hooks")))
