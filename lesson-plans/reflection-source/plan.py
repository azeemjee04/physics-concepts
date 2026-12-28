import re
S=[
('Sawal: aik jagah image, doosri jagah sirf colour',[
('lake','Calm lake mein pahar ka image','Is calm lake ko dekhein. Pahar pani mein bilkul saaf nazar aa raha hai, jaise pani ke neeche bhi aik pahar ho.','Bol kar do second rukein, taake manzar dekh liya jaye'),
('sky','Blue sky','Ab sky ko dekhein. Sky har taraf se blue nazar aata hai, magar us mein kisi cheez ka image nahin banta.',''),
('two','Farq kya hai?','Dono jagah light ne apni direction badli hai. Phir aik jagah image bana, aur doosri jagah sirf colour nazar aaya. Aisa kyun? Is liye ke lake par light ki reflection hui, aur sky mein light ki scattering. Aaj hum in dono ka farq samjhein ge.','Reflection aur scattering, dono lafzon par zor dein')]),
('Reflection kya hai?',[
('b1','Light surface se wapas aati hai','Light air mein chalti hui pani ki surface tak pohanchti hai. Us ka kuch hissa pani ke andar chala jata hai, aur baqi hissa wapas air mein aa jata hai. Light ka surface se takra kar usi medium mein wapas aana reflection kehlata hai.','Definition do baar bolein'),
('i50','Normal, i aur r','Jahan light surface se takrati hai, wahan surface par 90 degree ki aik line khenchein. Isay normal kehte hain. Aane wali light aur normal ke darmiyan angle, angle of incidence hai, yani i. Wapas jane wali light aur normal ke darmiyan angle, angle of reflection hai, yani r.','Angles hamesha normal se naapte hain, surface se nahin'),
('i30','Law of reflection: i = r','i aur r hamesha barabar hote hain. Light 50 degree par aaye to 50 par wapas jati hai, 30 par aaye to 30 par. Yani reflection mein light ki direction fix hai. Hum pehle se bata sakte hain ke light kahan jaye gi.','Reflection Lab mein angle badal kar dikhayein')]),
('Smooth aur rough surface',[
('b2','Smooth surface: regular reflection','Calm pani ki surface smooth hai, is liye har jagah normal aik hi direction mein hai. Parallel light reflect ho kar bhi parallel rehti hai. Light ki tarteeb nahin tooti, is liye pahar ka saaf image nazar aata hai. Isay regular reflection kehte hain.',''),
('ripple','Ripples: image toot gaya','Ab hawa chali aur pani par ripples ban gaye. Dekhein, pahar ka image toot gaya.','Do second khamosh rahein'),
('d2','Rough surface: irregular reflection','Ripples ki wajah se har jagah normal ki direction alag hai, is liye light different directions mein jati hai. Lekin aham baat ye hai: har point par ab bhi i, r ke barabar hai. Is liye ye bhi reflection hi hai. Isay irregular reflection kehte hain.','Teeno points par i = r dikhayein: 29°, 36°, 53°')]),
('Scattering kya hai?',[
('one','Chhota particle, har direction','Ab surface ki jagah aik bohat chhota particle lein, jaise air ka molecule. Light us ke electrons ko vibrate karati hai, aur ye electrons light ki nayi waves har direction mein bhejte hain. Isay scattering kehte hain.','Arrows par ungli rakh kar har direction dikhayein'),
('mol','Yahan i = r nahin hota','Yahan na koi surface hai, na normal. Is liye i aur r ka sawal hi paida nahin hota. Aap particle ke kisi bhi taraf khare hon, kuch na kuch scattered light aap ki eye tak zaroor aati hai.',''),
('bars','Colour ka farq','Aam mirror red, green aur blue ko taqreeban barabar reflect karta hai, is liye mirror mein colours wohi nazar aate hain. Lekin air ka molecule blue light ko red se taqreeban chaar guna zyada scatter karta hai. Isi liye sky blue nazar aata hai.','')]),
('Asal wajah: dono mein electrons hi kaam karte hain',[
('few','Aik dilchasp sawal','Mirror aur pani bhi molecules se bane hain. Un ke electrons bhi vibrate karte hain aur har direction mein waves bhejte hain. Phir mirror se light sirf aik direction mein kyun aati hai?','Sawal pooch kar rukein. Ye video ka sab se aham sawal hai'),
('many','Surface: waves aik direction mein add up hoti hain','Surface par beshumar electrons aik doosre ke bohat qareeb hote hain. Un sab ki waves sirf aik direction mein in phase hoti hain, aur wahan add up ho kar strong ban jati hain. Ye wohi direction hai jahan i, r ke barabar hai. Baqi directions mein waves aik doosre ko cancel kar deti hain.','"In phase" ka matlab: crest ke sath crest'),
('air','Air: molecules door door hain','Air ke molecules door door hain, aur un ki koi tarteeb nahin. Is liye un ki waves mil kar koi aik direction nahin banatin, aur side ki directions mein poori tarah cancel bhi nahin hotin. Light har taraf phail jati hai. Yehi scattering hai.','')]),
('Farq aik nazar mein',[
('cmp','Reflection aur scattering sath sath','Ab dono ko sath dekhein. Reflection surface par hoti hai, aur light aik fix direction mein jati hai. Scattering chhote particle se hoti hai, aur light har direction mein jati hai. Reflection image bana sakti hai, scattering image nahin banati.','Is table (section 3) ko screen par bhi dikhaya jaye ga'),
('quiz','Reflection ya scattering?','Ab aap batayein: lake mein pahar? Reflection. Blue sky? Scattering. Sunset par reddish Sun? Scattering. White clouds? Scattering. Aur mirror mein aap ka face? Reflection.','Har sawal ke baad do second rukein, phir jawab dein'),
('two','Do sentence mein poori baat','To yaad rakhein: reflection mein light surface se wapas aati hai aur i, r ke barabar hota hai. Scattering mein chhote particles light ko different directions mein phaila dete hain. Ab simulation khud chala kar practice karein, link description mein hai.','')])]
n=0;t=0;rows='';plan=''
mm=lambda x:f'{int(x)//60}:{int(x)%60:02d}'
see=['Lake aur sky ka comparison','Light surface par, normal, i = r','Calm pani, phir ripples','Molecule se nikalti hui waves, colours','Electrons ki waves: add up aur cancel','Side by side comparison, chaar misalein']
for k,(nm,st) in enumerate(S,1):
    a0=t;body=''
    for im,ti,say,tip in st:
        n+=1;d=round(len(say.split())/2.0+2+2*say.count('?')*(im in('quiz','few')));body+=f'<div class=c><div><img src="p/{im}.jpg"><p class=p><b>{mm(t)} to {mm(t+d)}</b> ({d} s) &nbsp; Step {n}</p></div><div><p class=ti>{ti}</p><p class=ro>{say}</p>'+(f'<p class=tip>Ishara: {tip}</p>' if tip else '')+'</div></div>';t+=d
    i=body.index('</div></div>')+12
    rows+=f'<div class=keep><h3 class=ph>Part {k}: {nm} <span>{mm(a0)} to {mm(t)}</span></h3>{body[:i]}</div>{body[i:]}'
    plan+=f'<tr><td>{k}</td><td>{nm}</td><td>{see[k-1]}</td><td class=nw>{mm(a0)} to {mm(t)}</td></tr>'
D=[('Kahan hoti hai','Surface par, jo wavelength se bohat bari hai: mirror, pani, metal','Chhote particles se: air molecule, smoke particle, cloud ka water drop'),
('Light kahan jati hai','Aik fix direction mein: i = r','Different directions mein'),
('Law','i = r, har point par','Koi i = r nahin, kyunke surface aur normal nahin'),
('Image','Smooth surface par saaf image banta hai','Image nahin banta'),
('Colour','Aam mirror aur pani mein colours taqreeban barabar reflect hote hain','Bohat chhote particle blue ko sab se zyada scatter karte hain. Bare water drops saare colours ko taqreeban barabar'),
('Electrons ki waves','Aik direction mein add up, baqi mein cancel','Koi aik direction nahin banti, light phail jati hai'),
('Misalein','Mirror mein face, lake mein pahar','Blue sky, reddish Sun, white clouds')]
M=[('"Irregular reflection mein i = r nahin hota."','Har point par i = r hota hai. Sirf normal ki direction har jagah alag hoti hai.'),
('"Irregular reflection aur scattering aik hi cheez hain."','Irregular reflection surface se hoti hai aur har point par i = r hai. Is lesson mein scattering ka matlab chhote particles se light ka phailna hai. Kuch books rough surface se phailne wali light ko bhi scattering keh deti hain.'),
('"Sky blue is liye hai ke us mein sea reflect hota hai."','Sky blue hai kyunke air molecules blue light ko zyada scatter karte hain.'),
('"Scattering mein light ka colour badal jata hai."','Har wave ka apna colour wohi rehta hai. Bas blue waves ki tadaad zyada hoti hai.')]
Q=[('Kya reflection bhi asal mein electrons ki bheji hui waves se banti hai?','Ji. Fizik mein buniyad aik hi hai: electrons vibrate kar ke nayi waves bhejte hain. Surface par ye waves sirf i = r wali direction mein add up hoti hain (kuch light surface ke andar bhi jati hai, wo refraction hai).'),
('Surface kitni smooth ho to image banega?','Jab surface ki oonch neech light ki wavelength se kaafi kam ho. Light ki wavelength taqreeban 0.4 se 0.7 micrometre hai, is liye polished mirror smooth hai aur deewar rough.'),
('Kya har mirror colours ko barabar reflect karta hai?','Aam silver ya aluminium ka mirror taqreeban barabar karta hai. Gold aur copper blue ko kam reflect karte hain, is liye un ka apna colour nazar aata hai.'),
('Blue 4.4 guna kahan se aaya?','Bohat chhote particle ke liye scattering 1/λ<sup>4</sup> ke mutabiq hoti hai: (680/470)<sup>4</sup> ≈ 4.4. Isay hum "taqreeban chaar guna" kehte hain.'),
('Cloud white kyun, blue kyun nahin?','Cloud ke water drops wavelength se bohat bare hain, is liye wo saare colours ko taqreeban barabar scatter karte hain.')]
Q[0]=(Q[0][0],Q[0][1].replace('Fizik','Physics'))
css='''@font-face{font-family:L;src:url(lexend-latin-400-normal.woff2);font-weight:400}@font-face{font-family:L;src:url(lexend-latin-700-normal.woff2);font-weight:700}@page{size:A4;margin:14mm 14mm 16mm}*{box-sizing:border-box}body{font:11pt/1.5 L;color:#14213d;margin:0}h1{font-size:22pt;line-height:1.2;color:#12266a;margin:0 0 4px}h2{font-size:15pt;color:#a03c00;margin:20px 0 8px;break-after:avoid}p{margin:0 0 5px}.key{background:#fff4e2;border:1px solid #f0b665;border-radius:8px;padding:9px 13px;margin:12px 0}ol{margin:4px 0;padding-left:20px}.br+table{font-size:12pt}.br+table td{padding:10px}table{border-collapse:collapse;width:100%;font-size:10.5pt}th{background:#12266a;color:#fff;text-align:left}td,th{border:1px solid #b9c4de;padding:6px 8px;vertical-align:top}tr{break-inside:avoid}td:first-child{font-weight:700}.nw{white-space:nowrap}.ph{background:#12266a;color:#fff;padding:6px 11px;border-radius:6px;margin:14px 0 8px;font-size:12.5pt;break-after:avoid}.ph span{float:right;font-weight:400}.c{display:grid;grid-template-columns:72mm 1fr;gap:12px;border:1px solid #c6cfe4;border-radius:8px;padding:8px;margin-bottom:8px;break-inside:avoid}.keep{break-inside:avoid}.c img{width:100%;border-radius:5px;display:block}.p{font-size:9.5pt;margin:4px 0 0}.ti{color:#12266a;font-weight:700;margin:0 0 3px}.ro{font-size:12pt;line-height:1.55}.tip{color:#a03c00;font-size:10.5pt}.q{break-inside:avoid;margin-bottom:8px}.br{break-before:page}'''
h=f'''<!DOCTYPE html><html lang=ur-Latn><meta charset=utf-8><title>Lesson Plan: Reflection and Scattering</title><style>{css}</style>
<h1>Lesson Plan: Reflection kya hai, aur scattering se kaise different hai?</h1><p>Video ke liye speaking guide, taqreeban {mm(t)} minutes &nbsp;|&nbsp; Muhammad Azeem Sharif &nbsp;|&nbsp; Physics Concepts by Azeem</p>
<div class=key><b>Poori baat do sentence mein</b><br><b>Reflection:</b> light surface se aik fix direction mein wapas aati hai, i = r.<br><b>Scattering:</b> chhote particles light ko different directions mein phaila dete hain.</div>
<h2>1. Plan aur time</h2><table><tr><th>Part<th>Topic<th>Screen par kya hoga<th>Time</tr>{plan}</table>
<h2>2. Recording kaise karein</h2><ol><li>Aik waqt mein aik part record karein.</li><li>Sentences apne lafzon mein bol sakte hain. Tasveerein aap ki awaz ke mutabiq set ki jayein gi.</li><li>Aahista bolein, taqreeban do lafz fi second.</li><li>Ghalti ho to do second khamosh rahein aur wohi sentence dobara bol dein. Ghalti kaat di jaye gi.</li></ol>
<h2 class=br>3. Farq ka table</h2><table><tr><th><th>Reflection<th>Scattering</tr>{''.join(f'<tr><td>{a}<td>{b}<td>{c}</tr>' for a,b,c in D)}</table>
<h2 class=br>4. Kya bolna hai, tasveer ke sath</h2>{rows}
<h2>5. Aam ghaltiyan</h2>{''.join(f'<div class=q><b>{a}</b><br>{b}</div>' for a,b in M)}
<h2>6. Teacher ke liye: students ye pooch sakte hain</h2>{''.join(f'<div class=q><b>{a}</b><br>{b}</div>' for a,b in Q)}
<h2>7. Class mein simulation</h2><ol><li><b>Reflection Lab</b>, Law of reflection: angle badlein aur dikhayein ke i aur r hamesha barabar hain. Phir Smooth and rough: surface badal kar dekhein ke image kab toot jata hai.</li><li><b>Scattering Lab</b>, Light and particle: eye ko particle ke gird ghumayein. Har taraf se light milti hai, jab ke mirror mein sirf aik direction se milti hai.</li></ol>
<p class=tip>Not to scale: waves, electrons aur particles bare kar ke dikhaye gaye hain. Asal mein molecule light ki wavelength se hazaar guna se bhi chhota hota hai.</p>'''
open('plan.html','w').write(h);print(mm(t),n)
