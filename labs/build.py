# shell.html + core.js + one lab -> its shared address in offline-simulations/ (one file, works without internet).
# Style comes from scattering-lab/lab.html, so all Labs look the same. "Kaise chalayein?" text is in help.json.
import re,json,sys
R='../';L=open(R+'scattering-lab/lab.html').read();css=re.search(r'<style>\n(.*?)</style>',L,re.S)[1]+open('help.css').read()
w=open(R+'worksheets/What_Is_Scattering_Worksheet.html').read();css=css.replace('/*FONT*/',''.join(x for x in re.findall(r'@font-face\{[^}]*\}',w) if 'font-family:L' in x))
sw=re.search(r"<script>(if\('serviceWorker'.*?)</script>",open(R+'older-simulations/Particle_Size_and_Scattering_Offline.html').read(),re.S)[1]
def help_html(k,h): # description under the simulation: the guide of the open screen, then what the Lab is about
    li=lambda a:''.join(f'<li>{x}</li>' for x in a)
    g=''.join(f'<article data-s="{i}"><h2>Screen {i+1}: {x["name"]}</h2><div class="two"><div><h3>Kya karein</h3><ul>{li("<b>"+a+":</b> "+b for a,b in x["do"])}</ul></div><div><h3>Kya dekhein</h3><p>{x["see"]}</p><h3>Challenge</h3><p>Simulation ke neeche likha Challenge poora karein. Sahi hone par us ki wajah nazar aaye gi.</p></div></div></article>' for i,x in enumerate(h["screens"]))
    return f'<main id="help" tabindex="-1">{g}<section><h2>{h["title"]}</h2><div class="two"><p>{h["what"]}</p><div><h3>Aap kya seekhein ge</h3><ul>{li(h["learn"])}</ul></div></div></section></main>'
if __name__=='__main__':
    H=json.load(open('help.json'))
    for k,h in H.items():
        if not h.get('file'):continue
        s=open('shell.html').read();js=open('core.js').read()+open(k+'.js').read()+'start();\n'+open('help.js').read()+sw
        for a,b in dict(TITLE=h['title'],DESC=h['desc'],IMG=h['file'],NAME=h['name'],WS=h['ws'],CSS=css,HELP=help_html(k,h),JS=js).items():s=s.replace('%'+a+'%',b)
        open(R+f'offline-simulations/{h["file"]}_Offline.html','w').write(s);print(k,len(s))
