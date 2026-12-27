# lab.html + fonts + offline support -> offline-simulations/Scattering_Lab_Offline.html (one file, works without internet)
import re
R='../';w=open(R+'worksheets/What_Is_Scattering_Worksheet.html').read()
f=''.join(x for x in re.findall(r'@font-face\{[^}]*\}',w) if 'font-family:L' in x)
sw=re.search(r"<script>(if\('serviceWorker'.*?)</script>",open(R+'offline-simulations/Particle_Size_and_Scattering_Offline.html').read(),re.S)[1]
s=open('lab.html').read().replace('/*FONT*/',f).replace('/*SW*/',sw)
open(R+'offline-simulations/Scattering_Lab_Offline.html','w').write(s);print(len(s))
