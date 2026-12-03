/* Custom Branding: the "Branding" panel (sidebar). Upload your images, pick colors, save. No restart needed. */
const TEXT = {
  pl: {
    title: "EXLIMEN Branding", intro: "Personalizacja ekranu logowania, uruchamiania i aplikacji.",
    identity: "Identyfikacja", name: "Nazwa", nameHelp: "Nazwa systemu i aplikacji.",
    shortName: "Krótka nazwa", shortHelp: "Nazwa pod ikoną aplikacji.",
    loadingText: "Tekst ładowania", loadingHelp: "Tekst pod animacją.",
    welcomeText: "Powitanie", welcomeHelp: "Tekst na ekranie logowania.",
    footerLink: "Odnośnik pomocy", footerHelp: "Dokumentacja lub kontakt.",
    footerDefault: "Dokumentacja Home Assistant", footerHide: "Ukryj", footerWhatsapp: "WhatsApp", footerInstagram: "Instagram",
    footerWhatsappValue: "Numer WhatsApp z kodem kraju", footerInstagramValue: "Nazwa użytkownika Instagram",
    images: "Grafiki", logo: "Logo", logoHelp: "Logo logowania i ładowania.", blackBg: "Usuń czarne tło logo", autoIcon: "Utwórz ikonę z logo", icon: "Ikona aplikacji (kwadrat)", maskable: "Ikona adaptacyjna Android",
    chooseFile: "Wybierz plik", noImage: "Brak grafiki", colors: "Kolory", background: "Tło", accent: "Akcent", text: "Tekst",
    options: "Opcje", hideHa: "Ukryj logo Home Assistant podczas ładowania", hideOhf: "Ukryj stopkę Open Home Foundation", sidebarTitle: "Zastąp nazwę w menu bocznym", tabTitle: "Zastąp tytuł karty przeglądarki",
    preview: "Podgląd ładowania", save: "Zapisz", reset: "Przywróć domyślne", saved: "Zapisano. Odśwież Ctrl+F5. Zainstalowaną PWA może być konieczne zainstalować ponownie.",
    uploading: "Przesyłanie…", failed: "Błąd: ", confirmReset: "Usunąć ustawienia brandingu i przesłane grafiki?", backupNote: "Personalizacja wyglądu; nie zmienia automatyzacji."
  },
  en: {
    title: "EXLIMEN Branding",
    intro: "Your name, logo and colors on the login page, the loading screen and the installed app. Changes apply as soon as you save.",
    identity: "Identity", name: "Name", nameHelp: "Shown in the tab title, sidebar and as the app name.",
    shortName: "Short name", shortHelp: "Name under the app icon on the phone (about 12 letters).",
    loadingText: "Loading text", loadingHelp: "Text under the spinner. Leave empty to hide it.",
    welcomeText: "Login screen text", welcomeHelp: "Replaces \"Welcome Home!\" on the login page. Leave empty to keep the default.",
    footerLink: "Help link (bottom of login page)", footerHelp: "Replace it with a WhatsApp or Instagram button, or remove it.",
    footerDefault: "Default (link to Home Assistant docs)", footerHide: "Remove it", footerWhatsapp: "WhatsApp button", footerInstagram: "Instagram button",
    footerWhatsappValue: "WhatsApp number (with country code, e.g. 5564999999999)", footerInstagramValue: "Instagram username (e.g. iot_now_automacoes)",
    images: "Images", logo: "Logo", logoHelp: "Shown on the loading screen and the login page. PNG, JPEG, WebP or SVG.",
    blackBg: "My logo has a black background (make it transparent)",
    autoIcon: "Create the app icon from the logo", icon: "App icon (square)", maskable: "Maskable icon (Android)",
    chooseFile: "Choose file", noImage: "no image yet",
    colors: "Colors", background: "Background", accent: "Accent", text: "Text",
    options: "Options", hideHa: "Hide the Home Assistant logo on the loading screen",
    hideOhf: "Hide the \"Open Home Foundation\" footer", sidebarTitle: "Replace the sidebar title", tabTitle: "Replace the browser tab title",
    preview: "Preview (loading screen)", save: "Save", reset: "Reset to default",
    saved: "Saved. Reload the page with Ctrl+F5 to see it. Apps that are already installed must be uninstalled and installed again to get the new icon.",
    uploading: "Uploading…", failed: "Something went wrong: ", confirmReset: "Remove all branding and the uploaded images?",
    backupNote: "Tip: this only changes what your instance shows; it does not touch your configuration.",
  },
  pt: {
    title: "EXLIMEN Branding",
    intro: "Seu nome, logo e cores na tela de login, na tela de carregamento e no app instalado. As mudanças valem assim que você salva.",
    identity: "Identidade", name: "Nome", nameHelp: "Aparece no título da aba, na barra lateral e como nome do app.",
    shortName: "Nome curto", shortHelp: "Nome embaixo do ícone no celular (uns 12 caracteres).",
    loadingText: "Texto de carregamento", loadingHelp: "Texto embaixo da bolinha. Deixe vazio para esconder.",
    welcomeText: "Texto da tela de login", welcomeHelp: "Substitui \"Bem-vindo ao lar!\" na tela de login. Deixe vazio para manter o padrão.",
    footerLink: "Link de ajuda (rodapé da tela de login)", footerHelp: "Troca por um botão do WhatsApp ou Instagram, ou remove.",
    footerDefault: "Padrão (link para a documentação do Home Assistant)", footerHide: "Remover", footerWhatsapp: "Botão do WhatsApp", footerInstagram: "Botão do Instagram",
    footerWhatsappValue: "Número do WhatsApp (com DDI, ex: 5564999999999)", footerInstagramValue: "Usuário do Instagram (ex: iot_now_automacoes)",
    images: "Imagens", logo: "Logo", logoHelp: "Aparece na tela de carregamento e na de login. PNG, JPEG, WebP ou SVG.",
    blackBg: "Minha logo tem fundo preto (tornar transparente)",
    autoIcon: "Criar o ícone do app a partir da logo", icon: "Ícone do app (quadrado)", maskable: "Ícone maskable (Android)",
    chooseFile: "Escolher arquivo", noImage: "nenhuma imagem ainda",
    colors: "Cores", background: "Fundo", accent: "Destaque", text: "Texto",
    options: "Opções", hideHa: "Esconder o logo do Home Assistant na tela de carregamento",
    hideOhf: "Esconder o rodapé \"Open Home Foundation\"", sidebarTitle: "Trocar o título da barra lateral", tabTitle: "Trocar o título da aba do navegador",
    preview: "Prévia (tela de carregamento)", save: "Salvar", reset: "Voltar ao padrão",
    saved: "Salvo. Recarregue a página com Ctrl+F5 para ver. Apps já instalados precisam ser desinstalados e instalados de novo para pegar o ícone novo.",
    uploading: "Enviando…", failed: "Algo deu errado: ", confirmReset: "Remover toda a marca e as imagens enviadas?",
    backupNote: "Dica: isso só muda o que a sua instância mostra; não mexe na sua configuração.",
  },
};

const DEFAULT_COLORS = { background_color: "#04060a", accent_color: "#00d9ff", text_color: "#eef7ff" };

function loadImage(file) {
  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(file);
    const img = new Image();
    img.onload = () => { URL.revokeObjectURL(url); resolve(img); };
    img.onerror = () => { URL.revokeObjectURL(url); reject(new Error("could not read the image")); };
    img.src = url;
  });
}

/** Draw the logo on a canvas (max 900 px wide), optionally turning a black background transparent, trimmed. */
function processLogo(img, removeBlack) {
  const nw = img.naturalWidth || 600, nh = img.naturalHeight || 200;
  const sc = Math.min(1, 900 / nw);
  const w = Math.max(1, Math.round(nw * sc)), h = Math.max(1, Math.round(nh * sc));
  const c = document.createElement("canvas");
  c.width = w; c.height = h;
  const ctx = c.getContext("2d", { willReadFrequently: true });
  ctx.drawImage(img, 0, 0, w, h);
  const data = ctx.getImageData(0, 0, w, h);
  const px = data.data;
  if (removeBlack) {
    for (let i = 0; i < px.length; i += 4) {
      const m = Math.max(px[i], px[i + 1], px[i + 2]) / 255;
      const a = Math.min(1, Math.max(0, (m - 0.045) * 1.12));
      if (a > 0.004) { px[i] = Math.min(255, px[i] / a); px[i + 1] = Math.min(255, px[i + 1] / a); px[i + 2] = Math.min(255, px[i + 2] / a); }
      else { px[i] = px[i + 1] = px[i + 2] = 0; }
      px[i + 3] = Math.round(a * 255);
    }
    ctx.putImageData(data, 0, 0);
  }
  // trim transparent borders
  let x0 = w, y0 = h, x1 = 0, y1 = 0;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    if (px[(y * w + x) * 4 + 3] > 14) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  }
  if (x1 <= x0 || y1 <= y0) return c;
  const pad = 14;
  const sx = Math.max(0, x0 - pad), sy = Math.max(0, y0 - pad);
  const sw = Math.min(w, x1 + pad) - sx, sh = Math.min(h, y1 + pad) - sy;
  const out = document.createElement("canvas");
  out.width = sw; out.height = sh;
  out.getContext("2d").drawImage(c, sx, sy, sw, sh, 0, 0, sw, sh);
  return out;
}

function makeIcon(logoCanvas, size, bg, fill) {
  const c = document.createElement("canvas");
  c.width = c.height = size;
  const ctx = c.getContext("2d");
  ctx.fillStyle = bg; ctx.fillRect(0, 0, size, size);
  const max = size * fill;
  const sc = Math.min(max / logoCanvas.width, max / logoCanvas.height);
  const w = logoCanvas.width * sc, h = logoCanvas.height * sc;
  ctx.drawImage(logoCanvas, (size - w) / 2, (size - h) / 2, w, h);
  return c;
}

const toBlob = (canvas) => new Promise((res) => canvas.toBlob(res, "image/png"));

class CustomBrandingPanel extends HTMLElement {
  constructor() {
    super();
    this._s = {};
    this._defaults = {};
    this._ready = false;
    this._status = "";
    this._busy = false;
    this._tab = "identity";
    this._menuAccounts = [];
  }
  set hass(h) {
    this._hass = h;
    this._t = TEXT[(h.language || "en").toLowerCase().split("-")[0]] || TEXT.en;
    if (!this._started) { this._started = true; this._load(); }
    const menu = this.querySelector("ha-menu-button");
    if (menu) { menu.hass = h; menu.narrow = this._narrow; }
    this._themeDiag();
  }
  set narrow(v) { this._narrow = v; const m = this.querySelector("ha-menu-button"); if (m) m.narrow = v; }
  set panel(_v) {}
  set route(_v) {}

  async _load() {
    try {
      const r = await this._hass.callWS({ type: "exlimen_branding/get" });
      this._s = { ...r.settings };
      this._defaults = r.defaults || {};
      this._ready = true;
      this._render();
    } catch (e) {
      this.textContent = String(e.message || e);
    }
  }

  _val(k) { return this._s[k] !== undefined ? this._s[k] : (this._defaults[k] ?? ""); }
  _color(k) { const v = this._val(k); return /^#[0-9a-fA-F]{6}$/.test(v) ? v : DEFAULT_COLORS[k]; }

  _render() {
    const t = this._t, s = this._s;
    const pl = (this._hass.language || "").startsWith("pl");
    const tr = (a,b) => pl ? a : b;
    const tabs = [["setup",tr("Kreator","Setup")],["identity",t.identity],["colors",t.colors],["studio","Theme Studio"],["login",tr("Logowanie","Login")],["loading",tr("Uruchamianie","Loading")],["icons",tr("Ikony","Icons")],["options",t.options],["menu",tr("Menu boczne","Sidebar")],["support",tr("Serwis","Support")],["backup",tr("Import / eksport","Import / export")],["diagnostics",tr("Diagnostyka","Diagnostics")]];
    const visible = k => this._tab === k ? "" : "hidden";
    const widthRow = (k,label,def) => `<div class="row"><b>${label}</b><label><input type="range" min="120" max="700" step="10" data-k="${k}" value="${this._esc(this._val(k)||def)}"> <output>${this._esc(this._val(k)||def)} px</output></label></div>`;
    const profiles = [["Ocean","#091827","#00D5DF","#F5F7FA"],["Fire","#101215","#FF7100","#F5F5F5"],["Light","#F2F5F7","#008C85","#102438"]];
    const imgRow = (key, label, help) => `
      <div class="row">
        <div class="lab"><b>${label}</b>${help ? `<small>${help}</small>` : ""}</div>
        <div class="img"><span class="thumb ${key}">${s[key] ? `<img src="${this._esc(s[key])}" alt="">` : `<em>${t.noImage}</em>`}</span>
          <label class="btn small">${t.chooseFile}<input type="file" accept="image/*" data-up="${key}" hidden></label></div>
      </div>`;
    this.innerHTML = `
      <style>
        :host, exlimen-branding-panel { display:block; background:var(--primary-background-color); min-height:100%; color:var(--primary-text-color); }
        exlimen-branding-panel .bar{ display:flex; align-items:center; gap:8px; height:56px; padding:0 16px; background:var(--app-header-background-color, var(--card-background-color)); border-bottom:1px solid var(--divider-color); }
        exlimen-branding-panel .bar h1{ font-size:20px; font-weight:500; margin:0; }
        exlimen-branding-panel { width:100%; min-width:0; box-sizing:border-box; }
        exlimen-branding-panel .wrap { width:100%; max-width:1120px; margin:0 auto; padding:24px; box-sizing:border-box; display:grid; gap:16px; }
        exlimen-branding-panel [hidden] { display:none !important; }
        exlimen-branding-panel .tabs{display:flex;flex-wrap:wrap;gap:8px;}
        exlimen-branding-panel .tabs button[aria-pressed=true]{background:var(--primary-color);color:var(--primary-background-color);}
        exlimen-branding-panel .profile{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px;}
        exlimen-branding-panel .hex{max-width:110px;}
        exlimen-branding-panel .login-preview{padding:24px;display:grid;place-items:center;gap:16px;border-radius:12px;}
        exlimen-branding-panel .login-preview img{max-width:100%;height:auto;}
        exlimen-branding-panel .login-preview .mock-form{width:min(100%,360px);box-sizing:border-box;border:1px solid currentColor;border-radius:12px;padding:20px;display:grid;gap:12px;}
        exlimen-branding-panel .mock-field{border:1px solid currentColor;border-radius:5px;padding:12px;}
        exlimen-branding-panel .mock-button{padding:10px;text-align:center;border-radius:20px;font-weight:bold;}
        exlimen-branding-panel .preview img{object-fit:contain;}
        @media(max-width:640px){exlimen-branding-panel .wrap{padding:12px;}}
        exlimen-branding-panel .intro{ color:var(--secondary-text-color); margin:4px 2px 0; }
        exlimen-branding-panel .card{ background:var(--card-background-color); border:1px solid var(--divider-color); border-radius:14px; padding:16px 18px; }
        exlimen-branding-panel .card h2{ font-size:16px; margin:0 0 12px; }
        exlimen-branding-panel .row{ display:grid; grid-template-columns:minmax(140px,1fr) 2fr; gap:12px; align-items:center; padding:8px 0; border-top:1px solid var(--divider-color); }
        exlimen-branding-panel .row:first-of-type{ border-top:0; }
        exlimen-branding-panel .lab small{ display:block; color:var(--secondary-text-color); font-size:12px; margin-top:2px; }
        exlimen-branding-panel input[type=text], exlimen-branding-panel select{ width:100%; box-sizing:border-box; padding:10px 12px; border-radius:8px; border:1px solid var(--divider-color); background:var(--primary-background-color); color:var(--primary-text-color); font:inherit; }
        exlimen-branding-panel input[type=color]{ width:56px; height:36px; padding:0; border:1px solid var(--divider-color); border-radius:8px; background:none; }
        exlimen-branding-panel input[type=checkbox]{accent-color:var(--primary-color);}
        exlimen-branding-panel .colors{ display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
        exlimen-branding-panel .colors label{ display:flex; flex-direction:column; gap:6px; font-size:13px; color:var(--secondary-text-color); }
        exlimen-branding-panel .img{ display:flex; align-items:center; gap:12px; flex-wrap:wrap; }
        exlimen-branding-panel .thumb{ display:grid; place-items:center; min-width:120px; height:64px; padding:6px; border-radius:10px; background:#04060a; border:1px solid var(--divider-color); }
        exlimen-branding-panel .thumb.icon, exlimen-branding-panel .thumb.icon_maskable{ width:64px; min-width:64px; }
        exlimen-branding-panel .thumb img{ max-width:200px; max-height:52px; object-fit:contain; } exlimen-branding-panel .thumb.icon img, exlimen-branding-panel .thumb.icon_maskable img { max-width:52px; }
        exlimen-branding-panel .thumb em{ color:#8896a6; font-size:11px; }
        exlimen-branding-panel .btn{ display:inline-flex; align-items:center; justify-content:center; padding:9px 16px; border-radius:20px; border:1px solid var(--primary-color); color:var(--primary-color); background:transparent; cursor:pointer; font:inherit; font-weight:500; }
        exlimen-branding-panel .btn.primary{ background:var(--primary-color); color:var(--text-primary-color, #fff); }
        exlimen-branding-panel .btn.small{ padding:6px 12px; font-size:13px; } exlimen-branding-panel .btn[disabled] { opacity:.5; pointer-events:none; }
        exlimen-branding-panel .chk{ display:flex; align-items:center; gap:8px; padding:6px 0; }
        exlimen-branding-panel .preview{ display:grid; place-items:center; height:220px; border-radius:12px; position:relative; overflow:hidden; }
        exlimen-branding-panel .preview .in{ display:flex; flex-direction:column; align-items:center; gap:18px; }
        exlimen-branding-panel .preview img{ max-width:60%; max-height:70px; } exlimen-branding-panel .ring { width:30px; height:30px; border-radius:50%; border:3px solid; animation:sp 1s linear infinite; }
        exlimen-branding-panel .preview small{ font:600 10px Roboto,Arial; letter-spacing:.3em; text-transform:uppercase; }
        @keyframes sp { to { transform:rotate(360deg); } }
        exlimen-branding-panel .actions{ display:flex; gap:12px; align-items:center; flex-wrap:wrap; }
        exlimen-branding-panel .status{ color:var(--secondary-text-color); font-size:13px; flex:1; min-width:200px; }
        @media (max-width:640px) { exlimen-branding-panel .row { grid-template-columns:1fr; } exlimen-branding-panel .colors { grid-template-columns:1fr 1fr; } }
      </style>
      <div class="bar"><ha-menu-button></ha-menu-button><h1>${t.title}</h1></div>
      <div class="wrap">
        <p class="intro">${t.intro} · v1.0.0</p><nav class="tabs" aria-label="Branding">${tabs.map(([k,l])=>`<button class="btn" data-tab="${k}" aria-pressed="${this._tab===k}">${l}</button>`).join("")}</nav>
        <section class="card" ${visible("identity")}><h2>${t.identity}</h2>
          <div class="row"><div class="lab"><b>${t.name}</b><small>${t.nameHelp}</small></div><input type="text" data-k="name" value="${this._esc(s.name)}"></div>
          <div class="row"><div class="lab"><b>${t.shortName}</b><small>${t.shortHelp}</small></div><input type="text" data-k="short_name" value="${this._esc(s.short_name)}"></div>
          <label class="chk"><input type="checkbox" data-b="dynamic_logo" ${this._bool("dynamic_logo") ? "checked" : ""}> ${tr("Dynamiczne logo EXLIMEN (SVG)","Dynamic EXLIMEN logo (SVG)")}</label>
          ${imgRow("logo", t.logo, t.logoHelp)}
          <label class="chk"><input type="checkbox" id="blackbg"> ${t.blackBg}</label>
          <label class="chk"><input type="checkbox" id="autoicon"> ${t.autoIcon}</label>
        </section>
        <section class="card" ${visible("loading")}><h2>${tr("Uruchamianie","Loading")}</h2>
          ${widthRow("loading_logo_width",tr("Szerokość logo","Logo width"),440)}
          <div class="row"><div class="lab"><b>${tr("Czas animacji startowej","Startup animation duration")}</b><small>${tr("Minimalny czas wyświetlania. 0 = standardowe ładowanie.","Minimum display time. 0 = normal loading.")}</small></div><label><input type="range" min="0" max="10" step="0.5" data-k="loading_duration" value="${this._esc(this._val("loading_duration") || "3")}"> <output>${this._esc(this._val("loading_duration") || "3")} s</output></label></div>
          <div class="row"><div class="lab"><b>${t.loadingText}</b><small>${t.loadingHelp}</small></div><input type="text" data-k="loading_text" value="${this._esc(s.loading_text !== undefined ? s.loading_text : (this._defaults.loading_text || ""))}"></div>
          <div class="preview" id="pv"></div>
        </section>
        <section class="card" ${visible("login")}><h2>${tr("Logowanie","Login")}</h2>
          ${widthRow("login_logo_width",tr("Szerokość logo","Logo width"),380)}
          <div class="row"><div class="lab"><b>${t.welcomeText}</b><small>${t.welcomeHelp}</small></div><input type="text" data-k="welcome_text" value="${this._esc(s.welcome_text)}"></div>
          <div class="row"><div class="lab"><b>${t.footerLink}</b><small>${t.footerHelp}</small></div>
            <select data-k="footer_link">
              <option value="" ${!s.footer_link ? "selected" : ""}>${t.footerDefault}</option>
              <option value="hide" ${s.footer_link === "hide" ? "selected" : ""}>${t.footerHide}</option>
              <option value="whatsapp" ${s.footer_link === "whatsapp" ? "selected" : ""}>${t.footerWhatsapp}</option>
              <option value="instagram" ${s.footer_link === "instagram" ? "selected" : ""}>${t.footerInstagram}</option>
            </select>
          </div>
          ${s.footer_link === "whatsapp" || s.footer_link === "instagram" ? `
          <div class="row"><div class="lab"><b>${s.footer_link === "whatsapp" ? t.footerWhatsappValue : t.footerInstagramValue}</b></div>
            <input type="text" data-k="footer_link_value" value="${this._esc(s.footer_link_value)}"></div>` : ""}
          <div class="login-preview" id="login-preview"></div>
        </section>
        <section class="card" ${visible("icons")}><h2>${tr("Ikony aplikacji","App icons")}</h2>
          <p>${tr("Wygeneruj sygnet X w aktualnej kolorystyce. Zastępuje obie zapisane ikony.","Generate X icons in current colors. Replaces both uploaded icons.")}</p>
          <button class="btn" id="generate-icons">${tr("Generuj ikony X","Generate X icons")}</button>
          ${imgRow("icon", t.icon)}
          ${imgRow("icon_maskable", t.maskable)}
        </section>
        <section class="card" ${visible("colors")}><h2>${t.colors}</h2>
          <div class="profile">${profiles.map(([n,b,a,tx])=>`<button class="btn" data-profile="${n}" style="border-color:${a}">${n}</button>`).join("")}</div>
          <p class="intro">${tr("Profile zmieniają logowanie i ładowanie. Źródło kolorystyki określa zachowanie po zalogowaniu. PNG zachowuje własne kolory.","Profiles change login and loading. Color source controls branding after login. Uploaded PNG retains its colors.")}</p>
          <div class="row"><div class="lab"><b>${tr("Źródło kolorystyki","Color source")}</b><small>${tr("Globalny ustawia domyślny motyw HA przy zapisie; użytkownik musi wybrać motyw domyślny w profilu.","Global sets the HA default theme on save; users must select the default theme in their profile.")}</small></div><select data-k="color_source">${[["user",tr("Indywidualny motyw użytkownika","User theme")],["global",tr("Globalny profil EXLIMEN","Global EXLIMEN profile")],["mixed",tr("Mieszany: globalne logo i favicon","Mixed: global logo and favicon")]].map(([k,l])=>`<option value="${k}" ${(this._val("color_source")||"user")===k?"selected":""}>${l}</option>`).join("")}</select></div>
          <div class="colors">
            <label>${t.background}<input type="color" data-k="background_color" value="${this._color("background_color")}"><input class="hex" type="text" data-hex="background_color" value="${this._color("background_color")}" maxlength="7"></label>
            <label>${t.accent}<input type="color" data-k="accent_color" value="${this._color("accent_color")}"><input class="hex" type="text" data-hex="accent_color" value="${this._color("accent_color")}" maxlength="7"></label>
            <label>${t.text}<input type="color" data-k="text_color" value="${this._color("text_color")}"><input class="hex" type="text" data-hex="text_color" value="${this._color("text_color")}" maxlength="7"></label>
          </div>
          <div class="row"><div class="lab"><b>${tr("Diagnostyka motywu","Theme diagnostics")}</b><small id="theme-diag"></small></div><div><button class="btn" id="sync-theme">${tr("Synchronizuj motyw ponownie","Sync theme again")}</button><p id="theme-result" role="status"></p></div></div>
        </section>
        <section class="card" ${visible("studio")}><h2>Theme Studio</h2><div id="theme-studio"></div></section>
        <section class="card" ${visible("options")}><h2>${t.options}</h2>
          <div class="row"><b>${tr("Szerokość logo menu","Sidebar logo width")}</b><label><input type="range" min="90" max="210" step="5" data-k="sidebar_logo_width" value="${this._esc(this._val("sidebar_logo_width")||185)}"> <output>${this._esc(this._val("sidebar_logo_width")||185)} px</output></label></div>
          ${[["dynamic_favicon", tr("Dynamiczny favicon", "Dynamic favicon")],["hide_ha_logo", t.hideHa], ["hide_open_home_foundation", t.hideOhf], ["sidebar_title", t.sidebarTitle], ["tab_title", t.tabTitle]].map(([k, l]) =>
            `<label class="chk"><input type="checkbox" data-b="${k}" ${this._bool(k) ? "checked" : ""}> ${l}</label>`).join("")}
        </section>

        <section class="card" ${visible("menu")}><h2>${tr("Menu boczne","Sidebar")}</h2>
          <label class="chk"><input type="checkbox" data-b="menu_enabled" ${this._bool("menu_enabled") ? "checked" : ""}> ${tr("Włącz profile menu","Enable menu profiles")}</label>
          <p>${tr("Administrator zawsze ma pełne menu. Ukrywanie pozycji nie ogranicza uprawnień. Nowe pozycje są domyślnie widoczne.","Admins always retain the full menu. Hiding items is not access control. New items are visible by default.")}</p>
          <div id="menu-config"></div>
          <button class="btn" id="menu-reload">${tr("Odśwież listę użytkowników","Refresh users")}</button>
          <button class="btn" id="menu-clear">${tr("Przywróć pełne menu","Restore full menu")}</button>
        </section>
        <section class="card" ${visible("support")}><h2>${tr("Dane serwisowe","Support details")}</h2>
          <label class="chk"><input type="checkbox" data-b="support_enabled" ${this._bool("support_enabled") ? "checked" : ""}> ${tr("Udostępnij dane serwisowe zalogowanym użytkownikom","Share support details with signed-in users")}</label>
          ${[["company",tr("Firma / instalator","Installer")],["phone",tr("Telefon","Phone")],["email","E-mail"],["website",tr("Strona WWW (https://)","Website (https://)")],["hours",tr("Godziny kontaktu","Support hours")],["installation",tr("Nazwa / numer instalacji","Installation name / ID")],["note",tr("Informacje dla klienta","Client information")]].map(([k,l])=>`<div class="row"><b>${l}</b><input type="text" maxlength="${k==="note"?1000:200}" data-k="support_${k}" value="${this._esc(this._val("support_"+k)||"")}"></div>`).join("")}
          <p>${tr("Zapisz ustawienia, następnie otwórz Pomoc techniczna w menu. Widoczność panelu ustawisz w zakładce Menu boczne. Nie wpisuj haseł ani danych dostępowych.","Save, then open Technical support in the sidebar. Configure visibility in Sidebar. Do not enter credentials.")}</p>
        </section>
        <section class="card" ${visible("backup")}><h2>${tr("Kopie i szablony brandingu","Branding backups and templates")}</h2>
          <p>${tr("Eksport obejmuje ostatnio zapisane ustawienia, grafiki, kolory, reguły menu i dane serwisu. Zawiera profile Theme Studio, ale nie inne pliki motywów HA, automatyzacje, encje ani dashboardy.","Exports saved settings, images, colors, menu rules and support details. Does not include automations, entities, dashboards or HA theme files.")}</p>
          <div class="row"><div><b>${tr("Szablon przenośny","Portable template")}</b><small>${tr("Bez przypisań kont, numeru instalacji i notatki klienta. Zawiera dane kontaktowe instalatora.","Excludes account assignments, installation ID and client note. Includes installer contact details.")}</small></div><button class="btn" id="export-portable">${tr("Eksportuj szablon","Export template")}</button></div>
          <div class="row"><div><b>${tr("Kopia lokalna","Local backup")}</b><small>${tr("Zawiera także identyfikatory kont i dane instalacji. Przechowuj bezpiecznie.","Includes account IDs and installation details. Store securely.")}</small></div><button class="btn" id="export-local">${tr("Eksportuj kopię","Export backup")}</button></div>
          <div class="row"><div><b>${tr("Import pliku JSON","Import JSON file")}</b><small>${tr("Zastępuje branding i grafiki. Szablon zachowuje lokalne przypisania kont, stan filtrowania oraz numer i notatkę instalacji. Najpierw wykonaj kopię lokalną.","Replaces branding and images. A template retains local account assignments, filtering state, installation ID and note. Export a local backup first.")}</small></div><input id="import-package" type="file" accept=".json,application/json"></div>
          <p>${tr("Limit grafik: 4 MiB łącznie. Import odtwarza motywy Theme Studio, ale nie instaluje dodatkowych paneli.","Image limit: 4 MiB total. Import restores Theme Studio themes but does not install additional panels.")}</p>
        </section>
        <section class="card" ${visible("setup")}><h2>EXLIMEN Setup</h2>
          <p>${tr("Kreator prowadzi przez istniejące ustawienia. Nie zmienia nic automatycznie. Przed zmianami w działającej instalacji wyeksportuj kopię lokalną.","The wizard guides you through existing settings. It changes nothing automatically. Export a local backup before editing an existing installation.")}</p>
          <div id="setup-step"></div>
        </section>
        <section class="card" ${visible("diagnostics")}><h2>${tr("Diagnostyka EXLIMEN","EXLIMEN diagnostics")}</h2>
          <p>${tr("Raport bez danych klientów, kont, adresów i sekretów. Kontrola lokalna nie zastępuje testu na rzeczywistym HA.","Report without customer data, accounts, addresses or secrets. Local checks do not replace testing on a running HA instance.")}</p>
          <div class="row"><button class="btn" id="diag-refresh">${tr("Sprawdź system","Check system")}</button><button class="btn" id="diag-download" disabled>${tr("Pobierz raport JSON","Download JSON report")}</button></div>
          <pre id="diag-report" style="white-space:pre-wrap;overflow-wrap:anywhere"></pre>
          <p>${tr("Aktualizacje: użyj zweryfikowanego pakietu od instalatora i skryptu wdrożeniowego. Brak automatycznego pobierania z nieustalonego repozytorium.","Updates: use a verified installer package and deployment script. No automatic downloads from an unconfigured repository.")}</p>
        </section>
        <div class="actions"><button class="btn primary" id="save">${t.save}</button><button class="btn" id="reset">${t.reset}</button>
          <span class="status" id="status">${this._esc(this._status)}</span></div>
        <p class="intro">${t.backupNote}</p>
      </div>`;
    const menu = this.querySelector("ha-menu-button");
    if (menu) { menu.hass = this._hass; menu.narrow = this._narrow; }
    this._profiles = profiles;
    this._wire();
    if(this._tab === "setup") this._renderSetup();
    if(this._tab === "studio") this._renderStudio();
    if(this._tab === "menu") this._renderMenu();
    this._preview();
    this._themeDiag();
  }

  _esc(v) { return String(v ?? "").replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;"); }
  _bool(k) { return this._s[k] !== undefined ? !!this._s[k] : this._defaults[k] !== false; }

  _themeDiag() {
    const el=this.querySelector("#theme-diag"); if(!el)return;
    const themes=this._hass?.themes || {};
    const ac=getComputedStyle(this).getPropertyValue("--primary-color").trim();
    el.textContent=`HA default: ${themes.default_theme || "?"} / dark: ${themes.default_dark_theme || "?"} | CSS: ${ac || "?"}`;
  }
  async _syncTheme() {
    if(this._busy)return;
    const el=this.querySelector("#theme-result");
    try {const r=await this._hass.callWS({type:"exlimen_branding/sync_theme"}); el.textContent=r.status+": "+r.message; this._themeDiag();}
    catch(e){el.textContent=String(e.message||e);}
  }
  _renderMenu() {
    const host=this.querySelector("#menu-config"); if(!host)return;
    const pl=(this._hass.language||"").startsWith("pl"), tr=(a,b)=>pl?a:b;
    const rules=this._s.menu_rules ||= {};
    const users=this._s.menu_users ||= {};
    const panels=this._hass.panels || {};
    const paths=new Map();
    for(const [key,p] of Object.entries(panels)) {
      const path="/"+(p.url_path||key).replace(/^\//,"");
      if(!p.title || ["/profile","/lovelace","/exlimen-branding"].includes(path))continue;
      paths.set(path,p.title);
    }
    // Sidebar links provide translated names and paths when available.
    const app=document.querySelector("home-assistant");
    function find(root){if(!root)return null;const hit=root.querySelector("ha-sidebar");if(hit)return hit;for(const e of root.querySelectorAll("*")){if(e.shadowRoot){const h=find(e.shadowRoot);if(h)return h;}}return null;}
    const sidebar=find(app?.shadowRoot);
    for(const a of sidebar?.shadowRoot?.querySelectorAll('a[href], ha-list-item-button, ha-list-item, [id^="sidebar-panel-"]')||[]) {
      const href=a.id?.startsWith("sidebar-panel-") ? "/"+a.id.slice(14) : (a.getAttribute("href")||a.href);
      if(!href||typeof href!=="string")continue;
      const u=new URL(href,location.origin), path=u.pathname.replace(/\/$/,"");
      if(u.origin===location.origin && paths.has(path)) paths.set(path,a.querySelector(".item-text")?.textContent.trim()||a.textContent.trim()||paths.get(path));
    }
    host.innerHTML=`<h3>${tr("Widoczność pozycji","Visible items")}</h3><div style="overflow:auto"><table style="width:100%;text-align:left;border-collapse:collapse"><thead><tr><th>${tr("Pozycja","Item")}</th><th>Admin</th><th>${tr("Klient","Client")}</th><th>Tablet</th></tr></thead><tbody>${[...paths].map(([path,label])=>`<tr><td style="padding:8px 0;border-bottom:1px solid var(--divider-color)">${this._esc(label)} <small style="opacity:.65">${this._esc(path)}</small></td><td>✓</td>${["client","tablet"].map(profile=>`<td><input type="checkbox" data-menu-profile="${profile}" data-menu-path="${this._esc(path)}" ${rules[profile]?.[path]!==false?"checked":""}></td>`).join("")}</tr>`).join("")}</tbody></table></div><h3>${tr("Przypisanie użytkowników","User assignment")}</h3><div>${this._menuAccounts.map(u=>`<div class="row"><b>${this._esc(u.name)}</b>${u.admin?"Administrator":`<select data-menu-user="${this._esc(u.id)}">${[["",tr("Pełne menu","Full menu")],["client",tr("Klient","Client")],["tablet","Tablet"]].map(([k,l])=>`<option value="${k}" ${(users[u.id]||"")===k?"selected":""}>${l}</option>`).join("")}</select>`}</div>`).join("") || tr("Brak listy użytkowników. Kliknij odśwież.","No users loaded. Click refresh.")}</div>`;
    const details=this._s.menu_details ||= {};
    const profile=this._menuEditProfile || "client";
    const custom=details[profile] ||= {};
    const ordered=[...paths].sort((a,b)=>(custom[a[0]]?.order ?? -1)-(custom[b[0]]?.order ?? -1));
    const section=document.createElement("section");
    section.innerHTML=`<h3>${tr("Nazwy, ikony i kolejność","Names, icons and order")}</h3><select id="menu-edit-profile"><option value="client">${tr("Klient","Client")}</option><option value="tablet">Tablet</option></select><p>${tr("Puste pola zachowują oryginalną nazwę i ikonę. Kolejność dotyczy pozycji w tej samej grupie menu.","Empty fields retain original names and icons. Order applies within the same menu group.")}</p><div id="menu-edit-rows">${ordered.map(([path,label],i)=>`<div class="row"><div><b>${this._esc(label)}</b><small> ${this._esc(path)}</small></div><div style="display:grid;gap:6px;grid-template-columns:repeat(2,minmax(0,1fr))"><input type="text" placeholder="${tr("Nazwa","Name")}" data-edit-name="${i}" value="${this._esc(custom[path]?.name||"")}"><input type="text" placeholder="mdi:home" data-edit-icon="${i}" value="${this._esc(custom[path]?.icon||"")}"><button class="btn small" data-move="${i}" data-dir="-1" ${i===0?"disabled":""}>↑</button><button class="btn small" data-move="${i}" data-dir="1" ${i===ordered.length-1?"disabled":""}>↓</button></div></div>`).join("")}</div><h3>${tr("Podgląd kolejności","Order preview")}</h3><div id="menu-order-preview"></div><button class="btn" id="menu-reset-details">${tr("Przywróć nazwy, ikony i kolejność","Reset names, icons and order")}</button>`;
    host.appendChild(section);
    const refreshPreview=()=>{const preview=section.querySelector("#menu-order-preview");preview.replaceChildren();for(const [path,label] of ordered){if(rules[profile]?.[path]===false)continue;const line=document.createElement("div");line.style.cssText="display:flex;align-items:center;gap:10px;padding:6px";if(custom[path]?.icon){const icon=document.createElement("ha-icon");icon.icon=custom[path].icon;line.appendChild(icon);}const text=document.createElement("span");text.textContent=custom[path]?.name||label;line.appendChild(text);preview.appendChild(line);}};
    refreshPreview();
    const selector=section.querySelector("#menu-edit-profile");selector.value=profile;selector.onchange=()=>{this._menuEditProfile=selector.value;this._renderMenu();};
    section.querySelectorAll("[data-edit-name]").forEach(el=>el.oninput=()=>{(custom[ordered[Number(el.dataset.editName)][0]] ||= {}).name=el.value;refreshPreview();});
    section.querySelectorAll("[data-edit-icon]").forEach(el=>el.oninput=()=>{const v=el.value.trim();el.setCustomValidity(!v||/^mdi:[a-z0-9-]+$/.test(v)?"":"mdi:home");(custom[ordered[Number(el.dataset.editIcon)][0]] ||= {}).icon=v;refreshPreview();});
    section.querySelectorAll("[data-move]").forEach(el=>el.onclick=()=>{const i=Number(el.dataset.move),j=i+Number(el.dataset.dir);if(j<0||j>=ordered.length)return;[ordered[i],ordered[j]]=[ordered[j],ordered[i]];ordered.forEach(([path],idx)=>{(custom[path] ||= {}).order=idx;});this._renderMenu();});
    section.querySelector("#menu-reset-details").onclick=()=>{details[profile]={};this._renderMenu();};
    host.querySelectorAll("[data-menu-profile]").forEach(el=>el.onchange=()=>{(rules[el.dataset.menuProfile] ||= {})[el.dataset.menuPath]=el.checked;refreshPreview();});
    host.querySelectorAll("[data-menu-user]").forEach(el=>el.onchange=()=>{if(el.value)users[el.dataset.menuUser]=el.value;else delete users[el.dataset.menuUser];});
  }
  async _loadMenuUsers(){try{this._menuAccounts=await this._hass.callWS({type:"exlimen_branding/menu_users"});this._renderMenu();}catch(e){this._setStatus(String(e.message||e));}}

  _renderStudio() {
    const host=this.querySelector('#theme-studio'); if(!host)return;
    const st=this._s.theme_studio ||= {profiles:{},active:''};st.profiles ||= {};st.active ||= '';
    const pl=(this._hass.language||'').startsWith('pl'), tr=(a,b)=>pl?a:b;
    const draft=this._studioDraft ||= {name:'Graphite',background:'#18181B',card:'#27272A',accent:'#A78BFA',text:'#FAFAFA',radius:14,border:true,shadow:false,auto:true};
    const esc=v=>this._esc(v);
    host.innerHTML=`<p>${tr('Zapisz profil, a następnie kliknij główny przycisk Zapisz. Zastosuj kopiuje kolory do brandingu. W trybie globalnym ustawia także domyślny motyw HA.','Save a profile, then click the main Save button. Apply copies colors to branding. Global mode also sets the HA default theme.')}</p>
      <div class="row"><b>${tr('Zapisane profile','Saved profiles')}</b><select id="studio-select"><option value="">${tr('Wybierz profil','Select profile')}</option>${Object.keys(st.profiles).map(n=>`<option value="${esc(n)}">${esc(n)}</option>`).join('')}</select></div>
      <div class="row"><b>${tr('Nazwa profilu','Profile name')}</b><input type="text" id="studio-name" maxlength="48" value="${esc(draft.name)}"></div>
      <div class="profile">${['Ocean','Fire','Light','Graphite'].map(n=>`<button class="btn" data-studio-preset="${n}">${n}</button>`).join('')}</div>
      <div class="colors" style="grid-template-columns:repeat(auto-fit,minmax(120px,1fr));margin:16px 0">${[['background',tr('Tło','Background')],['card',tr('Karty','Cards')],['accent',tr('Akcent','Accent')],['text',tr('Tekst','Text')]].map(([k,l])=>`<label>${l}<input type="color" data-studio-color="${k}" value="${esc(draft[k])}"><input type="text" data-studio-hex="${k}" maxlength="7" value="${esc(draft[k])}"></label>`).join('')}</div>
      <div class="row"><b>${tr('Zaokrąglenie kart','Card radius')}</b><label><input id="studio-radius" type="range" min="0" max="30" value="${draft.radius}"> <output id="studio-radius-out">${draft.radius} px</output></label></div>
      ${[['border',tr('Obramowanie kart','Card borders')],['shadow',tr('Cienie kart','Card shadows')],['auto',tr('Automatyczny kontrast','Automatic contrast')]].map(([k,l])=>`<label class="chk"><input type="checkbox" data-studio-bool="${k}" ${draft[k]?'checked':''}> ${l}</label>`).join('')}
      <div id="studio-preview" style="padding:18px;border-radius:12px;margin:16px 0"></div><p id="studio-contrast"></p>
      <div class="profile"><button class="btn" id="studio-store">${tr('Zapisz profil w edytorze','Store profile in editor')}</button><button class="btn primary" id="studio-apply">${tr('Zastosuj profil','Apply profile')}</button><button class="btn" id="studio-delete">${tr('Usuń profil','Delete profile')}</button><button class="btn" id="studio-clear">${tr('Wróć do profili fabrycznych','Return to factory profiles')}</button></div>
      <p>${tr('Aktywny profil:','Active profile:')} <b>${esc(st.active||'—')}</b></p><p>${tr('Profile są częścią kopii i szablonu JSON w zakładce Import / eksport.','Profiles are included in backup and template JSON under Import / export.')}</p>`;
    const presets={Ocean:['#091827','#102438','#00D5DF','#F5F7FA'],Fire:['#101215','#1C2025','#FF7100','#F5F5F5'],Light:['#F2F5F7','#FFFFFF','#008C85','#102438'],Graphite:['#18181B','#27272A','#A78BFA','#FAFAFA']};
    const refresh=()=>this._studioPreview();
    host.querySelector('#studio-name').oninput=e=>{draft.name=e.target.value;};
    host.querySelector('#studio-select').onchange=e=>{const n=e.target.value;if(n&&Object.hasOwn(st.profiles,n)){this._studioDraft={...st.profiles[n],name:n};this._renderStudio();}};
    host.querySelectorAll('[data-studio-preset]').forEach(el=>el.onclick=()=>{const n=el.dataset.studioPreset,[background,card,accent,text]=presets[n];this._studioDraft={...draft,name:n,background,card,accent,text};this._renderStudio();});
    host.querySelectorAll('[data-studio-color]').forEach(el=>el.oninput=()=>{const k=el.dataset.studioColor;draft[k]=el.value;const hex=host.querySelector(`[data-studio-hex="${k}"]`);hex.value=el.value;hex.setCustomValidity('');refresh();});
    host.querySelectorAll('[data-studio-hex]').forEach(el=>el.oninput=()=>{const k=el.dataset.studioHex;if(/^#[0-9a-f]{6}$/i.test(el.value)){draft[k]=el.value;host.querySelector(`[data-studio-color="${k}"]`).value=el.value;el.setCustomValidity('');refresh();}else el.setCustomValidity('#RRGGBB');});
    host.querySelector('#studio-radius').oninput=e=>{draft.radius=Number(e.target.value);host.querySelector('#studio-radius-out').textContent=draft.radius+' px';refresh();};
    host.querySelectorAll('[data-studio-bool]').forEach(el=>el.onchange=()=>{draft[el.dataset.studioBool]=el.checked;refresh();});
    const store=apply=>{const n=draft.name.trim();if(!/^[\p{L}\p{N}_ -]{1,48}$/u.test(n)||['__proto__','constructor','prototype'].includes(n)||[...host.querySelectorAll('[data-studio-hex]')].some(e=>!e.checkValidity())){this._setStatus(tr('Nieprawidłowa nazwa lub HEX','Invalid name or HEX'));return;}if(!Object.hasOwn(st.profiles,n)&&Object.keys(st.profiles).length>=30){this._setStatus('Max 30 profiles');return;}const {name,...p}=draft;p.text=this._studioText(p);st.profiles[n]=p;if(apply||st.active===n){st.active=n;Object.assign(this._s,{background_color:p.background,accent_color:p.accent,text_color:p.text});}this._studioDraft={...p,name:n};this._render();this._setStatus(tr('Profil w edytorze. Kliknij Zapisz, aby utrwalić.','Profile staged. Click Save to persist.'));};
    host.querySelector('#studio-store').onclick=()=>store(false);host.querySelector('#studio-apply').onclick=()=>store(true);
    host.querySelector('#studio-delete').onclick=()=>{const n=draft.name.trim();if(!Object.hasOwn(st.profiles,n)||!confirm(tr('Usunąć profil?','Delete profile?')))return;delete st.profiles[n];if(st.active===n){st.active='';Object.assign(this._s,{background_color:'#091827',accent_color:'#00D5DF',text_color:'#F5F7FA'});}this._render();};
    host.querySelector('#studio-clear').onclick=()=>{st.active='';Object.assign(this._s,{background_color:'#091827',accent_color:'#00D5DF',text_color:'#F5F7FA'});this._render();};
    refresh();
  }
  _studioRatio(a,b){const lum=c=>{const rgb=[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return rgb[0]*.2126+rgb[1]*.7152+rgb[2]*.0722;};const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);}
  _studioReadable(c){return this._studioRatio(c,'#000000')>=this._studioRatio(c,'#FFFFFF')?'#000000':'#FFFFFF';}
  _studioText(p){const score=t=>Math.min(this._studioRatio(p.background,t),this._studioRatio(p.card,t));if(!p.auto||score(p.text)>=4.5)return p.text;return ['#000000','#FFFFFF',p.text].reduce((a,b)=>score(b)>score(a)?b:a);}
  _studioPreview(){const p=this._studioDraft,el=this.querySelector('#studio-preview');if(!p||!el)return;const tx=this._studioText(p);const ct=tx;const at=this._studioReadable(p.accent);el.style.background=p.background;el.style.color=tx;el.innerHTML=`<h2 style="color:${tx}">EXLIMEN <span style="color:${p.accent}">CONTROL</span></h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(115px,1fr));gap:10px">${[['Salon','22.4 °C'],['PV','3.2 kW'],['SOC','78%'],['Alarm','OK']].map(([n,v])=>`<div style="background:${p.card};color:${ct};padding:14px;border-radius:${p.radius}px;border:${p.border?'1px solid '+ct:'0'};box-shadow:${p.shadow?'0 3px 12px rgba(0,0,0,.18)':'none'}"><small>${n}</small><h2 style="color:${ct}">${v}</h2></div>`).join('')}</div><div style="background:${p.accent};color:${at};padding:12px;margin-top:12px;text-align:center;border-radius:${p.radius}px">EXLIMEN</div>`;this.querySelector('#studio-contrast').textContent=`WCAG contrast: text/background ${this._studioRatio(tx,p.background).toFixed(2)}:1 | text/card ${this._studioRatio(ct,p.card).toFixed(2)}:1 | button ${this._studioRatio(at,p.accent).toFixed(2)}:1 (4.5:1 normal text)`+(Math.min(this._studioRatio(tx,p.background),this._studioRatio(ct,p.card))<4.5?" — Zmień tło lub tekst / Adjust background or text":"");}

  _renderSetup() {
    const host=this.querySelector('#setup-step'); if(!host)return;
    const pl=(this._hass.language||'').startsWith('pl'), tr=(a,b)=>pl?a:b;
    const steps=[
      [tr('Kopia i identyfikacja','Backup and identity'),tr('Wykonaj kopię lokalną. Ustaw nazwę systemu i wgraj logo.','Export a local backup. Set the system name and upload a logo.'),'identity'],
      [tr('Kolorystyka','Colors'),tr('Wybierz Ocean, Fire, Light lub utwórz własny motyw w Theme Studio.','Choose Ocean, Fire, Light or create a Theme Studio profile.'),'colors'],
      [tr('Profile użytkowników','User profiles'),tr('Ustaw reguły i przypisz konta klienta/tabletu. Administrator zachowuje pełne menu. Ukrywanie menu nie jest kontrolą dostępu.','Set rules and assign client/tablet accounts. Administrators retain the full menu. Hiding menu items is not access control.'),'menu'],
      [tr('Dane serwisowe','Support details'),tr('Ustaw numer instalacji, kontakt i zdecyduj, czy udostępnić dane.','Set installation ID, contact details and decide whether to share them.'),'support'],
      [tr('Weryfikacja','Review'),tr('Zapisz ustawienia, sprawdź diagnostykę, zaloguj się jako klient i wyeksportuj kopię.','Save settings, check diagnostics, sign in as a client and export a backup.'),'diagnostics']
    ];
    const i=Math.max(0,Math.min(steps.length-1,this._setupStep||0));
    const [title,desc,tab]=steps[i];
    host.innerHTML=`<h3>${i+1}/${steps.length} — ${title}</h3><p>${desc}</p><div class="row"><button class="btn" id="setup-open">${tr('Otwórz ustawienia','Open settings')}</button><button class="btn" id="setup-prev" ${i===0?'disabled':''}>${tr('Wstecz','Back')}</button><button class="btn" id="setup-next" ${i===steps.length-1?'disabled':''}>${tr('Dalej','Next')}</button></div><p>${tr('Wróć do zakładki Kreator, aby kontynuować. Ustawienia zapisujesz standardowym przyciskiem Zapisz.','Return to Setup to continue. Save using the standard Save button.')}</p>`;
    host.querySelector('#setup-open').onclick=()=>{this._tab=tab;this._render();if(tab==='menu')this._loadMenuUsers();};
    host.querySelector('#setup-prev').onclick=()=>{this._setupStep=i-1;this._renderSetup();};
    host.querySelector('#setup-next').onclick=()=>{this._setupStep=i+1;this._renderSetup();};
  }
  async _diagnostics() {
    const out=this.querySelector('#diag-report'), button=this.querySelector('#diag-download');
    button.disabled=true;this._diagnosticReport=null;out.textContent='...';
    try {const report=await this._hass.callWS({type:'exlimen_branding/diagnostics'});
      if(!out.isConnected)return;
      this._diagnosticReport=report;out.textContent=JSON.stringify(report,null,2);button.disabled=false;
    } catch(e){out.textContent=String(e.message||e);}
  }
  _downloadDiagnostics(){
    if(!this._diagnosticReport)return;
    const url=URL.createObjectURL(new Blob([JSON.stringify(this._diagnosticReport,null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=url;a.download='exlimen-diagnostics.json';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
  }

  _wire() {
    this.querySelector("#diag-refresh").onclick=()=>this._diagnostics();
    this.querySelector("#diag-download").onclick=()=>this._downloadDiagnostics();
    this.querySelector("#export-portable").onclick=()=>this._exportPackage(false);
    this.querySelector("#export-local").onclick=()=>this._exportPackage(true);
    this.querySelector("#import-package").onchange=e=>{const f=e.target.files[0];e.target.value="";if(f)this._importPackage(f);};
    this.querySelector("#menu-reload").onclick=()=>this._loadMenuUsers();
    this.querySelector("#menu-clear").onclick=()=>{this._s.menu_enabled=false;this._s.menu_rules={};this._s.menu_users={};this._s.menu_details={};this._render();};
    this.querySelector("#sync-theme").onclick=()=>this._syncTheme();
    this.querySelectorAll("[data-tab]").forEach(el=>el.onclick=()=>{this._tab=el.dataset.tab;this._render();if(this._tab==="menu")this._loadMenuUsers();});
    this.querySelectorAll("[data-profile]").forEach(el=>el.onclick=()=>{const p=this._profiles.find(x=>x[0]===el.dataset.profile);if(this._s.theme_studio)this._s.theme_studio.active="";Object.assign(this._s,{background_color:p[1],accent_color:p[2],text_color:p[3]});this._render();});
    this.querySelectorAll("[data-hex]").forEach(el=>el.addEventListener("input",()=>{const v=el.value;if(/^#[0-9a-f]{6}$/i.test(v)){this._s[el.dataset.hex]=v;if(this._s.theme_studio)this._s.theme_studio.active="";this.querySelector(`[data-k="${el.dataset.hex}"]`).value=v;el.setCustomValidity("");this._preview();}else el.setCustomValidity("#RRGGBB");}));
    this.querySelector("#generate-icons").onclick=()=>this._generateIcons();
    this.querySelectorAll("[data-k]").forEach((el) => {
      const isSelect = el.tagName === "SELECT";
      el.addEventListener(isSelect ? "change" : "input", () => {
        this._s[el.dataset.k] = el.value;
        if(["background_color","accent_color","text_color"].includes(el.dataset.k)&&this._s.theme_studio)this._s.theme_studio.active="";
        if (el.type === "color") {const hex=this.querySelector(`[data-hex="${el.dataset.k}"]`);if(hex){hex.value=el.value;hex.setCustomValidity("");}}
        if(el.type === "range") el.nextElementSibling.textContent=el.value+(el.dataset.k==="loading_duration"?" s":" px");
        if (isSelect) this._render(); else this._preview();
      });
    });
    this.querySelectorAll("[data-b]").forEach((el) => el.addEventListener("change", () => { this._s[el.dataset.b] = el.checked; this._preview(); }));
    this.querySelectorAll("[data-up]").forEach((el) => el.addEventListener("change", () => el.files[0] && this._upload(el.dataset.up, el.files[0])));
    this.querySelector("#save").addEventListener("click", () => this._save());
    this.querySelector("#reset").addEventListener("click", () => this._reset());
  }

  _preview() {
    const pv = this.querySelector("#pv");
    if (!pv) return;
    const bg = this._color("background_color"), ac = this._color("accent_color");
    pv.style.background = `radial-gradient(60% 70% at 50% 45%, color-mix(in srgb, ${ac} 18%, transparent), transparent 72%), ${bg}`;
    const logo = this._bool("dynamic_logo") ? `<img alt="EXLIMEN Control" src="data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 110"><path d="M22 20H51L115 91H86Z" fill="${this._color("text_color")}"/><path d="M91 15L128 7L52 92L13 103Z" fill="${ac}"/><path d="M140 20V92" stroke="${ac}"/><text x="155" y="58" font-family="Arial" font-size="42" font-weight="800" fill="${this._color("text_color")}">E<tspan fill="${ac}">X</tspan>LIMEN</text><text x="157" y="85" font-family="Arial" font-size="19" letter-spacing="7" fill="${this._color("text_color")}">CONTROL</text></svg>`)}">` : this._s.logo ? `<img src="${this._esc(this._s.logo)}" alt="">` : "";
    const txt = this._s.loading_text !== undefined ? this._s.loading_text : (this._defaults.loading_text || "");
    pv.innerHTML = `<div class="in">${logo}<div class="ring" style="border-color:color-mix(in srgb, ${ac} 16%, transparent);border-top-color:${ac};border-right-color:${ac}"></div>${txt ? `<small style="color:${ac}">${this._esc(txt)}</small>` : ""}</div>`;
    const previewLogo=pv.querySelector("img");if(previewLogo){previewLogo.style.width=Math.max(120,Math.min(700,Number(this._val("loading_logo_width"))||440))/2+"px";}
    const lp=this.querySelector("#login-preview");
    if(lp){const tx=this._color("text_color");lp.style.background=bg;lp.style.color=tx;lp.innerHTML=`${logo}<div class="mock-form"><h2>${this._esc(this._val("welcome_text")||"Welcome Home!")}</h2><div class="mock-field">${(this._hass.language||"").startsWith("pl")?"Nazwa użytkownika":"Username"}</div><div class="mock-field">••••••••</div><div class="mock-button" style="background:${ac};color:${bg}">${(this._hass.language||"").startsWith("pl")?"Zaloguj się":"Sign in"}</div></div>`;const im=lp.querySelector("img");if(im)im.style.width=Math.max(120,Math.min(700,Number(this._val("login_logo_width"))||380))/2+"px";}
  }

  async _generateIcons() {
    if(this._busy || !confirm((this._hass.language||"").startsWith("pl")?"Zastąpić obie ikony aplikacji?":"Replace both app icons?")) return;
    this._busy=true;
    try {
      for(const [kind,scale] of [["icon",0.95],["icon_maskable",0.68]]) {
        const c=document.createElement("canvas");c.width=c.height=512;
        const ctx=c.getContext("2d");ctx.fillStyle=this._color("background_color");ctx.fillRect(0,0,512,512);
        ctx.translate(256,256);ctx.scale(8*scale,8*scale);ctx.translate(-32,-32);
        ctx.fillStyle=this._color("text_color");ctx.fill(new Path2D("M10 12H23L54 50H41Z"));
        ctx.fillStyle=this._color("accent_color");ctx.fill(new Path2D("M44 11L58 7L21 53L6 57Z"));
        this._s[kind]=await this._post(kind,await toBlob(c));
      }
      this._render();this._setStatus((this._hass.language||"").startsWith("pl")?"Ikony zapisane. Zapisz pozostałe ustawienia osobno.":"Icons saved. Save other settings separately.");
    } catch(e){this._setStatus(this._t.failed+(e.message||e));} finally{this._busy=false;}
  }

  _setStatus(msg) { this._status = msg; const el = this.querySelector("#status"); if (el) el.textContent = msg; }

  async _post(kind, blob) {
    const resp = await this._hass.fetchWithAuth(`/api/exlimen_branding/upload/${kind}`, { method: "POST", body: blob, headers: { "Content-Type": blob.type || "image/png" } });
    if (!resp.ok) { let m = resp.statusText; try { m = (await resp.json()).message || m; } catch (e) { /* ignore */ } throw new Error(m); }
    return (await resp.json()).url;
  }

  async _upload(kind, file) {
    if(this._busy)return;
    const t = this._t;
    this._busy=true;
    try {
      if(file.size > 16 * 1024 * 1024) throw new Error("Source image exceeds 16 MiB");
      this._setStatus(t.uploading);
      const img = await loadImage(file);
      if(!img.naturalWidth || !img.naturalHeight || img.naturalWidth * img.naturalHeight > 16000000) throw new Error("Source image exceeds 16 MP");
      if (kind === "logo") {
        const canvas = processLogo(img, this.querySelector("#blackbg").checked);
        this._s.logo = await this._post("logo", await toBlob(canvas));
        if (this.querySelector("#autoicon").checked) {
          const bg = this._color("background_color");
          this._s.icon = await this._post("icon", await toBlob(makeIcon(canvas, 512, bg, 0.78)));
          this._s.icon_maskable = await this._post("icon_maskable", await toBlob(makeIcon(canvas, 512, bg, 0.56)));
        }
      } else {
        const c = document.createElement("canvas");
        c.width = c.height = 512;
        c.getContext("2d").drawImage(img, 0, 0, 512, 512);
        this._s[kind] = await this._post(kind, await toBlob(c));
      }
      this._render();
      this._setStatus("");
    } catch (e) {
      this._setStatus(t.failed + (e.message || e));
    } finally { this._busy=false; }
  }

  async _exportPackage(local) {
    if(this._busy)return;
    this._busy=true;
    try {
      const data=await this._hass.callWS({type:"exlimen_branding/export",local});
      const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:"application/json"}));
      const a=document.createElement("a");a.href=url;a.download=`exlimen-${local?"backup":"template"}-${new Date().toISOString().slice(0,10)}.json`;
      document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
      this._setStatus((this._hass.language||"").startsWith("pl")?"Wyeksportowano zapisane ustawienia.":"Saved settings exported.");
    } catch(e){this._setStatus(this._t.failed+(e.message||e));} finally{this._busy=false;}
  }
  async _importPackage(file) {
    if(this._busy)return;
    const pl=(this._hass.language||"").startsWith("pl");
    this._busy=true;
    try {
      if(file.size>6500000)throw new Error("File too large");
      const pkg=JSON.parse(await file.text());
      if(!pkg||pkg.format!=="exlimen-branding"||pkg.schema!==1||!["local","portable"].includes(pkg.scope))throw new Error("Unsupported backup format");
      const scope=pkg.scope==="local"?(pl?"kopia lokalna":"local backup"):(pl?"szablon przenośny":"portable template");
      if(!confirm((pl?"Zaimportować i zastąpić zapisany branding oraz grafiki? Niezapisane zmiany zostaną utracone. Typ: ":"Replace saved branding and images? Unsaved edits will be lost. Type: ")+scope))return;
      const r=await this._hass.callWS({type:"exlimen_branding/import",package:pkg});
      this._s={...r.settings};this._studioDraft=null;this._render();
      this._setStatus((pl?"Zaimportowano. Odśwież Ctrl+F5.":"Imported. Reload with Ctrl+F5.")+(r.theme_sync?" | "+r.theme_sync.status+": "+r.theme_sync.message:""));
    }catch(e){this._setStatus(this._t.failed+(e.message||e));}finally{this._busy=false;}
  }

  async _save() {
    const t = this._t;
    if(this._busy)return;
    if([...this.querySelectorAll("[data-hex]")].some(el=>!el.checkValidity())){this._setStatus("Invalid HEX (#RRGGBB)");return;}
    this._busy=true;
    try {
      const settings = { ...this._s };
      const r = await this._hass.callWS({ type: "exlimen_branding/save", settings });
      this._s = { ...r.settings };
      if (r.theme_sync && (settings.color_source === "global" || r.theme_sync.status === "error")) {
        this._setStatus(t.saved+" | Motyw HA: "+r.theme_sync.status+" – "+r.theme_sync.message);
        this._themeDiag();
        return;
      }
      this._setStatus(t.saved);
    } catch (e) {
      this._setStatus(t.failed + (e.message || e));
    } finally { this._busy=false; }
  }

  async _reset() {
    if(this._busy)return;
    const t = this._t;
    if (!confirm(t.confirmReset)) return;
    this._busy=true;
    try {
      await this._hass.callWS({ type: "exlimen_branding/reset" });
      this._s = {};
      this._studioDraft=null;
      this._render();
      this._setStatus(t.saved);
    } catch (e) {
      this._setStatus(t.failed + (e.message || e));
    } finally { this._busy=false; }
  }
}

if (!customElements.get("exlimen-branding-panel")) customElements.define("exlimen-branding-panel", CustomBrandingPanel);

// Read-only support panel. Contact details are fetched after authentication.
class ExlimenSupportPanel extends HTMLElement {
  set hass(h) {
    this._hass = h;
    if (!this._loaded) { this._loaded=true; this._load(); }
    const m=this.shadowRoot?.querySelector('ha-menu-button'); if(m){m.hass=h;m.narrow=this._narrow;}
  }
  set narrow(v){this._narrow=v;const m=this.shadowRoot?.querySelector('ha-menu-button');if(m)m.narrow=v;}
  set panel(v){} set route(v){}
  async _load(){
    if(!this.shadowRoot)this.attachShadow({mode:'open'});
    const r=this.shadowRoot, pl=(this._hass.language||'').startsWith('pl'), tr=(a,b)=>pl?a:b;
    r.innerHTML=`<style>:host{display:block;color:var(--primary-text-color);background:var(--primary-background-color);min-height:100%}.bar{display:flex;align-items:center;gap:12px;padding:12px 16px;border-bottom:1px solid var(--divider-color)}main{max-width:880px;margin:auto;padding:24px;box-sizing:border-box}.card{padding:24px;border:1px solid var(--divider-color);border-radius:14px;background:var(--card-background-color);margin:16px 0;overflow-wrap:anywhere}h1{font-size:22px;margin:0}h2{font-size:24px;margin:0 0 12px}.muted{color:var(--secondary-text-color)}.line{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;padding:14px 0;border-bottom:1px solid var(--divider-color)}a{color:var(--primary-color)}button{font:inherit;color:var(--primary-color);background:transparent;border:1px solid currentColor;border-radius:20px;padding:8px 16px;cursor:pointer}.note{white-space:pre-wrap}</style><div class="bar"><ha-menu-button></ha-menu-button><h1></h1></div><main><div class="card" id="body" role="status"></div><button id="refresh"></button></main>`;
    r.querySelector('h1').textContent=tr('Pomoc techniczna','Technical support');
    const menu=r.querySelector('ha-menu-button');menu.hass=this._hass;menu.narrow=this._narrow;
    const button=r.querySelector('#refresh');button.textContent=tr('Odśwież','Refresh');button.onclick=()=>this._load();
    const body=r.querySelector('#body');body.textContent=tr('Ładowanie…','Loading…');
    try {
      const s=await this._hass.callWS({type:'exlimen_branding/support'});
      body.replaceChildren();
      const add=(tag,text,cls)=>{const e=document.createElement(tag);e.textContent=text;if(cls)e.className=cls;body.appendChild(e);return e;};
      add('h2',s.name||'EXLIMEN Control');
      if(!s.enabled){add('p',tr('Dane serwisowe nie zostały udostępnione.','Support information has not been shared.'));return;}
      add('p',s.company||tr('Instalator','Installer'),'muted');
      const fields=[['phone',tr('Telefon','Phone')],['email','E-mail'],['website',tr('Strona WWW','Website')],['hours',tr('Godziny kontaktu','Support hours')],['installation',tr('Instalacja','Installation')]];
      for(const [key,label] of fields){const value=s[key];if(!value)continue;const line=document.createElement('div');line.className='line';const l=document.createElement('span');l.textContent=label;line.appendChild(l);let href='';if(key==='phone'&&/^\+?[0-9 ()-]{3,30}$/.test(value))href='tel:'+value.replace(/[ ()-]/g,'');if(key==='email'&&/^[^\s@?&#]+@[^\s@?&#]+\.[^\s@?&#]+$/.test(value))href='mailto:'+value;if(key==='website'){try{const u=new URL(value);if(u.protocol==='https:'||u.protocol==='http:')href=u.href;}catch(e){}}const v=document.createElement(href?'a':'span');v.textContent=value;if(href){v.href=href;if(key==='website'){v.target='_blank';v.rel='noopener noreferrer';}}line.appendChild(v);body.appendChild(line);}
      if(s.note)add('p',s.note,'note');
      add('p',`EXLIMEN Branding ${s.version} · Home Assistant ${this._hass.config?.version||''}`,'muted');
    } catch(e){body.textContent=tr('Nie udało się pobrać danych serwisowych.','Could not load support information.');}
  }
}
if(!customElements.get('exlimen-support-panel'))customElements.define('exlimen-support-panel',ExlimenSupportPanel);
