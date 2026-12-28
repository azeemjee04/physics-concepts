# lab.html + fonts + offline support -> every address in PAGES (one file each, works without internet).
# These addresses were already shared with students. Change lab.html, run this, and all of them update together.
import re,sys,json,os
R='../';w=open(R+'worksheets/What_Is_Scattering_Worksheet.html').read()
f=''.join(x for x in re.findall(r'@font-face\{[^}]*\}',w) if 'font-family:L' in x)
sw=re.search(r"<script>(if\('serviceWorker'.*?)</script>",open(R+'worksheets/What_Is_Scattering_Worksheet.html').read()+open(R+'older-simulations/Particle_Size_and_Scattering_Offline.html').read(),re.S)[1]
L='Scattering Lab: control the light and the particle'
PAGES={ # address: (title, first screen, its worksheet)
 'Scattering_Lab':(L,1,'Scattering_Lab'),
 'Scattering_of_Light':('Scattering of Light | Scattering Lab',1,'Scattering_of_Light'),
 'Scattering_of_Light_Simple':('Scattering of Light | Scattering Lab',1,'Scattering_of_Light'),
 'Scattering_with_Waves_3D':('Scattering of Light with Waves | Scattering Lab',1,'What_Is_Scattering'),
 'Particle_Size_and_Scattering':('Particle Size and Scattering | Scattering Lab',2,'How_Light_Is_Scattered'),
 'Why_Sun_Looks_Red_at_Sunset':('Why the Sun Looks Red at Sunset | Scattering Lab',3,'Red_Sun_at_Sunset')}
h=open('lab.html').read()
os.chdir(R+'labs');sys.path.insert(0,'.');from build import help_html # same "Kaise chalayein?" as the other Labs
h=h.replace('</style>',open('help.css').read()+'</style>',1).replace('<!--HELP-->',help_html('scattering',json.load(open('help.json'))['scattering'])).replace('/*HELPJS*/',open('help.js').read())
for p,(t,n,ws) in PAGES.items():
    s=h.replace('/*FONT*/',f).replace('/*SW*/',sw).replace(L,t).replace('/*START*/1',str(n)).replace('worksheets/Scattering_Lab_Worksheet','worksheets/'+ws+'_Worksheet')
    open(R+f'offline-simulations/{p}_Offline.html','w').write(s);print(p,len(s))
