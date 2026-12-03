"""Administrator-only ingress installer for bundled EXLIMEN Branding."""
import hmac
import html
import json
import secrets
import shutil
import tempfile
import threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

SOURCE = Path('/app/release/custom_components/exlimen_branding')
CONFIG = Path('/homeassistant')
DEST = CONFIG / 'custom_components/exlimen_branding'
BACKUPS = Path('/data/exlimen-backups')
LOCK = threading.Lock()
CSRF = secrets.token_urlsafe(32)

def version(path):
    try:
        return json.loads((path / 'manifest.json').read_text())['version']
    except (OSError, ValueError, KeyError):
        return 'not installed'

def copies():
    if not BACKUPS.exists():
        return []
    return sorted(p.name for p in BACKUPS.iterdir() if p.is_dir() and not p.is_symlink() and (p / 'record.json').is_file())

def copy(src, dst):
    if src.is_symlink() or any(p.is_symlink() for p in src.rglob('*')):
        raise ValueError('Symlink rejected')
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))

def replace(src):
    DEST.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=DEST.parent, prefix='.exlimen-') as tmp:
        stage, old = Path(tmp)/'new', Path(tmp)/'old'
        if src is not None:
            copy(src, stage)
        if DEST.exists():
            DEST.rename(old)
        try:
            if src is not None:
                stage.rename(DEST)
        except BaseException:
            if old.exists():
                old.rename(DEST)
            raise

def apply(action, backup):
    with LOCK:
        if not (CONFIG/'configuration.yaml').is_file() or DEST.parent.is_symlink() or DEST.is_symlink():
            raise ValueError('Invalid HA configuration path')
        if action == 'install':
            if DEST.exists():
                old = tuple(map(int, version(DEST).split('.')))
                new = tuple(map(int, version(SOURCE).split('.')))
                if old > new:
                    raise ValueError('Downgrade refused')
            BACKUPS.mkdir(parents=True, exist_ok=True)
            b = Path(tempfile.mkdtemp(prefix='backup-', dir=BACKUPS))
            had = DEST.exists()
            if had:
                copy(DEST, b/'component')
            (b/'record.json').write_text(json.dumps({'had_component':had}))
            replace(SOURCE)
            return 'Installed. Backup: '+b.name+'. Check configuration and restart Core.'
        if action == 'rollback' and backup in copies():
            b = BACKUPS/backup
            had = json.loads((b/'record.json').read_text())['had_component']
            if type(had) is not bool:
                raise ValueError('Invalid backup')
            if had and not (b/'component/manifest.json').is_file():
                raise ValueError('Incomplete backup')
            replace(b/'component' if had else None)
            return 'Code restored. Restart Core; settings are not restored.'
        raise ValueError('Invalid action')

def page(message=''):
    e=html.escape
    opts=''.join('<option>'+e(n)+'</option>' for n in copies())
    return f"""<!doctype html><html lang="pl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>EXLIMEN Installer</title><style>body{{background:#091827;color:#f5f7fa;font:16px system-ui;max-width:760px;margin:32px auto;padding:16px}}h1{{color:#00d5df}}button,input,select{{padding:10px;margin:8px}}section{{background:#102438;padding:20px;border-radius:12px}}</style><h1>EXLIMEN Installer 0.1.1 TEST</h1><section><h2>EXLIMEN Branding</h2><p>Na dysku: {e(version(DEST))} | Pakiet: {e(version(SOURCE))}</p><p>{e(message)}</p><p>Wykonaj pełny backup HA i eksport ustawień Branding. Wyłącz starsze Custom Branding przed aktywacją. Po instalacji sprawdź konfigurację i zrestartuj Core.</p><form method="post"><input type="hidden" name="csrf" value="{CSRF}"><label>Hasło instalatora <input type="password" name="password" required minlength="16"></label><p><label><input type="checkbox" name="confirm" value="yes" required> Mam backup i akceptuję zmianę kodu.</label></p><button name="action" value="install">Instaluj / aktualizuj / napraw</button><hr><select name="backup"><option value="">Wybierz kopię</option>{opts}</select><button name="action" value="rollback">Przywróć kod</button></form></section><p>Po pierwszej instalacji dodaj integrację EXLIMEN Branding w Urządzeniach i usługach. Restart Core wykonaj ręcznie. Rollback nie odtwarza ustawień ani grafik.</p></html>"""

class Handler(BaseHTTPRequestHandler):
    def respond(self,status,body):
        data=body.encode()
        self.send_response(status)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'")
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def allowed(self):
        return self.client_address[0]=='172.30.32.2'
    def do_GET(self):
        self.respond(200,page()) if self.allowed() else self.respond(403,'Forbidden')
    def do_POST(self):
        if not self.allowed():
            return self.respond(403,'Forbidden')
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=8192 or self.headers.get_content_type()!='application/x-www-form-urlencoded':
                return self.respond(400,'Invalid request')
            form=parse_qs(self.rfile.read(n).decode(),max_num_fields=8)
            get=lambda k:form.get(k,[''])[0]
            pw=json.loads(Path('/data/options.json').read_text())['installer_password']
            if not isinstance(pw,str) or len(pw)<16 or not hmac.compare_digest(pw.encode(),get('password').encode()) or not hmac.compare_digest(CSRF,get('csrf')) or get('confirm')!='yes':
                return self.respond(403,page('Invalid credentials or confirmation'))
            self.respond(200,page(apply(get('action'),get('backup'))))
        except Exception as exc:
            self.respond(400,page('Operation failed: '+str(exc)))

if __name__=='__main__':
    ThreadingHTTPServer(('0.0.0.0',8099),Handler).serve_forever()
