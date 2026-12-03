"""Validated theme definitions, independent of HA for testing."""
import json
import re
import os
import tempfile
from pathlib import Path

MARKER = '# EXLIMEN Theme Studio managed file\n'
FILENAME = 'exlimen_studio_generated.yaml'
COLORS = {'background':'#091827','card':'#102438','accent':'#00D5DF','text':'#F5F7FA'}

def luminance(color):
    rgb = [int(color[i:i+2],16)/255 for i in (1,3,5)]
    return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),rgb))

def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)

def readable(bg):
    return max(('#000000','#FFFFFF'),key=lambda c:contrast(c,bg))

def clean_studio(raw):
    if not isinstance(raw,dict): raise ValueError('Invalid theme studio settings')
    profiles=raw.get('profiles',{})
    if not isinstance(profiles,dict) or len(profiles)>30: raise ValueError('Maximum 30 custom profiles')
    result={}
    for name,p in profiles.items():
        if not isinstance(name,str) or not re.fullmatch(r'[\w -]{1,48}',name) or name!=name.strip() or name in ('__proto__','constructor','prototype') or not isinstance(p,dict): raise ValueError('Invalid theme name/profile')
        q={}
        for k,default in COLORS.items():
            v=p.get(k,default)
            if not isinstance(v,str) or not re.fullmatch(r'#[0-9a-fA-F]{6}',v): raise ValueError('Invalid color: '+k)
            q[k]=v.upper()
        radius=p.get('radius',14)
        if type(radius) is not int or not 0<=radius<=30: raise ValueError('Invalid radius')
        q['radius']=radius
        for k,d in [('border',True),('shadow',False),('auto',True)]:
            v=p.get(k,d)
            if type(v) is not bool: raise ValueError('Invalid option: '+k)
            q[k]=v
        if q['auto'] and min(contrast(q['background'],q['text']),contrast(q['card'],q['text']))<4.5:
            q['text']=max(('#000000','#FFFFFF',q['text']),key=lambda t:min(contrast(q['background'],t),contrast(q['card'],t)))
        result[name]=q
    active=raw.get('active','')
    if not isinstance(active,str) or (active and active not in result): raise ValueError('Unknown active profile')
    return {'profiles':result,'active':active}

def theme_name(name): return 'EXLIMEN Studio - '+name

def theme(p):
    b,c,a,t=(p[k] for k in ('background','card','accent','text'))
    ct=t
    at=readable(a)
    selected=a if contrast(a,b)>=4.5 else readable(b)
    result={'primary-color':a,'accent-color':a,'primary-background-color':b,'secondary-background-color':c,'card-background-color':c,'ha-card-background':c,'primary-text-color':t,'secondary-text-color':t,'text-primary-color':at,'sidebar-background-color':b,'sidebar-text-color':t,'sidebar-icon-color':t,'sidebar-selected-text-color':selected,'sidebar-selected-icon-color':selected,'app-header-background-color':b,'app-header-text-color':t,'divider-color': '#526070' if luminance(b)<.3 else '#BCC7CE','ha-card-border-radius':str(p['radius'])+'px','ha-card-border-width':'1px' if p['border'] else '0px','ha-card-border-color':'#526070' if luminance(c)<.3 else '#BCC7CE','ha-card-box-shadow':'0 3px 12px rgba(0,0,0,.18)' if p['shadow'] else 'none','ha-card-header-color':ct,'ha-color-text-primary':t,'ha-color-text-secondary':t,'state-active-color':a,'input-fill-color':c,'input-ink-color':ct,'modes':{('dark' if luminance(b)<.3 else 'light'):{}}}
    def mix(x,y,f):
        return '#' + ''.join(f'{round(int(x[i:i+2],16)*(1-f)+int(y[i:i+2],16)*f):02X}' for i in (1,3,5))
    for step in (5,10,20,30,40,50,60,70,80,90,95):
        result[f'ha-color-primary-{step:02d}']=mix('#000000',a,step/40) if step<=40 else mix(a,'#FFFFFF',(step-40)/60)
    return result

def atomic_write(path, data):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.exlimen-',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f: f.write(data)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def generate(path, studio):
    path=Path(path)
    old=path.read_bytes() if path.exists() else None
    if old is not None and not old.startswith(MARKER.encode()): raise ValueError('Refusing to overwrite unmanaged theme file')
    # JSON flow syntax is valid YAML; no user-controlled YAML interpolation.
    data=(MARKER+json.dumps({theme_name(n):theme(p) for n,p in studio['profiles'].items()},ensure_ascii=False,indent=2)+'\n').encode()
    if old!=data: atomic_write(path,data)
    return old,old!=data

def restore(path,old):
    if old is None: Path(path).unlink(missing_ok=True)
    else: atomic_write(path,old)
