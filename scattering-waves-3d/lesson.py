import re,json,subprocess,html
S=json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(require('./steps.cjs')))"]))
st=re.search(r'<style>.*?</style>',open('../lesson/film_plan.html').read(),re.S).group(0)
R=[x.split('|') for x in open('say.txt').read().strip().split('\n')];assert len(R)==len(S)
for s,(a,b) in zip(S,R):s['say'],s['tip']=a,b
t=0
for s in S:s['a']=t;t+=s['d'];s['b']=t
mm=lambda x:f'{x//60}:{x%60:02d}'
P=[('Questions','The four sky questions, and one answer: scattering',0,5),('Light as a wave','Wave, colours, wavelength, waves travelling together',5,11),('How scattering happens','Electrons vibrate and send out new waves',11,15),('Blue against red','Same molecule, two wavelengths',15,20),('Size of the particle','Molecule, fine smoke, cloud drop',20,26),('Why the sky is blue','Light from the Sun meets molecules everywhere',26,30),('Why the Sun is reddish','Short path at noon, long path at sunset',30,34),('Why clouds are white or dark','Big drops; thin and thick cloud',34,39),('All answers together','Four answers in four sentences',39,43)]
esc=lambda x:re.sub(r'([A-Za-z][A-Za-z0-9 ]*[A-Za-z0-9]|[A-Za-z])',r'<bdi dir=ltr>\1</bdi>',x)
rows='';n=0
for k,(nm,wh,i,j) in enumerate(P,1):
    rows+=f'<h3 class=ph>Part {k}: {nm} <span>{mm(S[i]["a"])} to {mm(S[j-1]["b"])}</span></h3>'
    for q in range(i,j):
        s=S[q];tip=f'<p class="tip">Ishara: {s["tip"]}</p>' if s['tip'] else ''
        rows+=f'<div class=c><div><img src="th/{q:02d}.jpg"><p class=p><b>{mm(s["a"])} to {mm(s["b"])}</b> &nbsp;({s["d"]} s) &nbsp; Step {q+1}</p></div><div><p class=ti>{html.escape(s["ti"]) or "The answer appears on the card"}</p><p class=ro>{s["say"]}</p>{tip}</div></div>'
plan=''.join(f'<tr><td>{k}</td><td>{nm}</td><td>{wh}</td><td>{mm(S[i]["a"])} to {mm(S[j-1]["b"])}</td></tr>' for k,(nm,wh,i,j) in enumerate(P,1))
N=[('Why do electrons vibrate, and not the nuclei?','The electric field of the light pulls both. A nucleus is thousands of times heavier, so it hardly moves.'),
('Why does the colour stay the same?','The electrons vibrate with the frequency of the incoming light. So the new wave has the same frequency and the same colour.'),
('Why is blue scattered more by a molecule?','Blue has a shorter wavelength, so a higher frequency. It makes the electrons vibrate faster, and faster vibration sends out stronger waves. The amount depends on 1/λ<sup>4</sup>: (680/470)<sup>4</sup> ≈ 4.4, so we say "about 4 times".'),
('Why does a bigger particle send light forward?','In the forward direction the waves from all parts of the particle arrive in step and add up. In the backward direction some come late, and many cancel.'),
('Why does a big drop scatter all colours nearly equally?','It is much bigger than every wavelength, so the difference between red and blue no longer matters.'),
('Why is the Sun nearly white at noon but red at sunset?','At sunset the light passes through much more air. Blue is scattered out of the beam on the way, and red is left.'),
('Why is a thick cloud dark from below?','Light is scattered again and again by many drops. Most of it leaves from the top, and little comes out below.')]
M=[('"The whole molecule vibrates."','Mainly the electrons vibrate.'),('"Red light is not scattered."','It is scattered, but less than blue.'),('"The sky is blue because it reflects the sea."','It is blue because air molecules scatter blue light.'),('"Dark clouds are dirty."','They are thick, so little light comes through.')]
h=f'''<!DOCTYPE html><meta charset=utf-8><title>Lesson: Scattering of Light</title>{st}<style>.ph{{background:#12266a;color:#fff;padding:5px 10px;border-radius:6px;margin:14px 0 8px;break-after:avoid;font-size:13pt}}.ph span{{float:right;font-weight:400}}.ro{{font-size:12.5pt;line-height:1.55;margin:2px 0 4px}}.ti{{color:#12266a;font-weight:700;margin:0 0 2px}}.tip{{color:#a03c00;font-size:10.5pt!important}}.c{{break-inside:avoid}}table td,table th{{text-align:left}}</style>
<h1>Lesson: Scattering of Light</h1><p>Speaking guide for the {mm(t)} film and its simulation &nbsp;|&nbsp; Muhammad Azeem Sharif &nbsp;|&nbsp; Physics Concepts by Azeem</p>
<div class=key><b>How to record</b><br>1. Play the silent film and keep this guide in front of you.<br>2. Start the sentences of each step when its picture appears. The time is written under every picture.<br>3. Speak slowly, about two words a second. Each picture stays about two seconds longer than its sentences.<br>4. If you finish early, stay silent and let the picture move. Do not run ahead.</div>
<h2>1. The story in five lines</h2><ol><li>Light is a wave. White light is many waves together: red is long, blue is short.</li><li>Light makes the electrons of a particle vibrate. The vibrating electrons send out new waves in many directions. This is scattering.</li><li>A tiny molecule scatters blue the most. A big drop scatters all colours nearly equally.</li><li>Air molecules make the sky blue. Over a long path they remove blue, so the Sun looks reddish.</li><li>Cloud drops are big, so a cloud is white. A thick cloud lets little light through, so it is dark from below.</li></ol>
<h2>2. Plan and timing</h2><table><thead><tr><th>Part</th><th>Name</th><th>What the students see</th><th>Time</th></tr></thead>{plan}</table>
<h2 class=b>3. What to say, picture by picture</h2>{rows}
<h2>4. The reasons behind each point (for you)</h2><ol>{"".join(f"<li><b>{a}</b><br>{b}</li>" for a,b in N)}</ol>
<h2>5. Common mistakes to correct</h2><ul>{"".join(f"<li><b>{a}</b> {b}</li>" for a,b in M)}</ul>
<h2>6. Using the simulation in class</h2><ul><li>The simulation has the same {len(S)} steps as this guide. Press <b>Next</b> after the sentences of each step, so you control the time.</li><li>In <b>Particle size</b>, move the slider from molecule to cloud drop and choose one colour at a time.</li><li>In <b>Red Sun</b>, move the Sun yourself and watch blue disappear. In <b>Clouds</b>, make the cloud thicker.</li><li>Drag to turn the view. Use the mouse wheel, or two fingers on a phone, to zoom.</li></ul>
<div class=key><b>Not to scale:</b> particles, waves and the distance of the Sun are drawn so that they can be seen. In reality the Sun is so far away that its rays reach us almost parallel, and a molecule is more than a thousand times smaller than the wavelength.</div>'''
assert 'سیدھ' not in h and 'آدھ' not in h
open('lesson.html','w').write(h)
