#!/usr/bin/env python3
"""Run after ANY change of a published page:  python3 tools/publish.py
1. Security: writes into every page a Content-Security-Policy with the sha-256 of its own scripts.
   The browser then refuses every other script, so code that is somehow put into a page cannot run.
2. App: writes the list of files and their sha-256 into sw.js, so phones get each change and never keep a broken file.
--check only tests that everything is up to date."""
import re,sys,glob,hashlib,base64,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));CHECK='--check' in sys.argv;stale=[]
H='https://azeemjee04.github.io';COUNT='https://abacus.jasoncameron.dev'
labs=['Scattering_Lab','Reflection_of_Light','Mirage','Why_Objects_Have_Colour']
PAGES=['index.html','offline.html','404.html','lectures/index.html','entry-test/index.html','entry-test/20-questions/index.html','entry-test/trial/index.html','physics-lab/index.html','admissions/index.html','admissions/criteria/index.html']+sorted(glob.glob('offline-simulations/*.html')+glob.glob('worksheets/*.html')+glob.glob('older-simulations/*.html'))
def write(f,s):
    if open(f,encoding='utf-8',newline='').read()!=s:
        stale.append(f)
        if not CHECK:open(f,'w',encoding='utf-8',newline='').write(s)
def policy(s,f):
    n=[ "'sha256-"+base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()+"'" for x in re.findall(r'<script>(.*?)</script>',s,re.S)]
    assert not re.search(r'<script[^>]+src=',s),f+': outside script'
    assert not re.search(r'<[a-z][^<>]*\son[a-z]+\s*=\s*["\']',re.sub(r'<script>.*?</script>','',s,flags=re.S)),f+': script inside a tag'
    # the 3D library is the one script file that is allowed: by its exact address, and the page checks its sha-384 (integrity)
    if "'three-parts.js'" in s:n.append(H+'/physics-concepts/'+os.path.dirname(f)+'/three-parts.js')
    c="default-src 'none'; script-src "+(' '.join(n) or "'none'")+"; style-src 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; media-src 'self'"+(' blob:' if '20-questions' in f else '')+"; manifest-src 'self'; worker-src 'self'; connect-src 'self' "+COUNT+"; frame-src 'self' "+H+"; base-uri 'none'; form-action 'none'; object-src 'none'"
    return c
for f in PAGES:
    s=open(f,encoding='utf-8',newline='').read();s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',s)
    m='<meta http-equiv="Content-Security-Policy" content="'+policy(s,f)+'">'
    s,c=re.subn(r'<meta charset="?utf-8"?>',lambda x:x[0]+m,s,count=1,flags=re.I);assert c==1,f
    write(f,s)
h=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest()[:32]
key=lambda f:re.sub(r'index\.html$','',f)
core=['index.html','offline.html','lectures/index.html','entry-test/index.html','entry-test/trial/index.html','physics-lab/index.html','admissions/index.html','admissions/criteria/index.html','manifest.webmanifest']+[f'offline-simulations/{x}_Offline.html' for x in labs]+sorted(x for x in glob.glob('site/*') if x.endswith(('.jpg','.png','.webp','.woff2')) and not x.endswith(('share.jpg','icon-512.png','icon-maskable.png')))
more=sorted(glob.glob('worksheets/*.html'))
s=open('sw.js').read()
for n,l in(('CORE',core),('MORE',more)):s=re.sub(r'const '+n+r' = \{.*?\};',lambda _:'const '+n+' = '+json.dumps({key(f):h(f) for f in l},indent=1)+';',s,flags=re.S)
write('sw.js',s)
kb=lambda l:sum(os.path.getsize(f) for f in l)//1024
print('core',len(core),'files',kb(core),'KB; worksheets',len(more),'files',kb(more),'KB')
print(('NOT UP TO DATE: ' if CHECK else 'updated: ')+', '.join(stale) if stale else 'everything is up to date');sys.exit(bool(CHECK and stale))
