# shell.html + core.js + one lab -> its shared address in offline-simulations/ (one file, works without internet).
# Style comes from scattering-lab/lab.html, so all Labs look the same. "Kaise chalayein?" text is in help.json.
import re,json,sys
R='../';L=open(R+'scattering-lab/lab.html').read();css=re.search(r'<style>\n(.*?)</style>',L,re.S)[1]+open('help.css').read()
w=open(R+'worksheets/What_Is_Scattering_Worksheet.html').read();css=css.replace('/*FONT*/',''.join(x for x in re.findall(r'@font-face\{[^}]*\}',w) if 'font-family:L' in x))
sw=re.search(r"<script>(if\('serviceWorker'.*?)</script>",open(R+'older-simulations/Particle_Size_and_Scattering_Offline.html').read(),re.S)[1]
def help_html(k,h):
    li=lambda a:''.join(f'<li>{x}</li>' for x in a)
    return f'<dialog id="help" data-k="{k}" aria-labelledby="hh"><div class="bd" tabindex="-1"><h2 id="hh">{h["title"]}</h2><p>{h["what"]}</p><h3>Kaise chalayein</h3><ol>{li(h["how"])}</ol><h3>Aap kya seekhein ge</h3><ul>{li(h["learn"])}</ul></div><form method="dialog"><button autofocus>Shuru karein</button></form></dialog>'
if __name__=='__main__':
    H=json.load(open('help.json'))
    for k,h in H.items():
        if not h.get('file'):continue
        s=open('shell.html').read();js=open('core.js').read()+open(k+'.js').read()+'start();\n'+open('help.js').read()+sw
        for a,b in dict(TITLE=h['title'],DESC=h['desc'],IMG=h['file'],NAME=h['name'],WS=h['ws'],CSS=css,HELP=help_html(k,h),JS=js).items():s=s.replace('%'+a+'%',b)
        open(R+f'offline-simulations/{h["file"]}_Offline.html','w').write(s);print(k,len(s))
