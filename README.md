# EXLIMEN Download

Test distribution: EXLIMEN Installer 0.1.1 / Branding 1.0.1.
Add https://github.com/wodzupl/EXLIMEN-Download to the Home Assistant OS app store repositories.
Install the app, configure an installer password of at least 16 characters, start it and open its web UI. Make a full HA backup first. Install Branding, check Core configuration, restart Core manually and add EXLIMEN Branding under Devices & services.
Do not activate legacy Custom Branding concurrently. This test installer bundles only the integration; optional YAML theme files are not installed. No live HAOS validation yet. Code rollback does not restore configuration or uploaded graphics.
Source license: see LICENSE and bundled integration LICENSE.
