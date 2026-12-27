# makes the Scattering Lab worksheet from the "What Is Scattering" page. Run: node shots_lab.cjs DIR && python3 build_lab.py DIR
import re,json,base64,random,subprocess as sp,sys
sys.path.insert(0,'.');from questions_lab import T
R='../';O=sys.argv[1]+'/';s=open(R+'What_Is_Scattering_Worksheet.html').read();Q=T['Q'];n=len(Q);r=random.Random('lab-1');pos=[i%4 for i in range(n)]
while True:
    r.shuffle(pos)
    if all(not(pos[i]==pos[i+1]==pos[i+2]) for i in range(n-2)):break
def pic(k,w=900,crop=None):
    c=['convert',O+k+'.png']+(['-crop',crop,'+repage'] if crop else [])+['-resize',f'{w}x','-quality','82',O+k+'.jpg'];sp.check_call(c);return 'data:image/jpeg;base64,'+base64.b64encode(open(O+k+'.jpg','rb').read()).decode()
D=[];W=[]
for (c,p,q,a,why,wr),k in zip(Q,pos):
    wr=wr[:];r.shuffle(wr);wr.insert(k,(a,''));assert len({x[0] for x in wr})==4
    D.append([c,p,q,[x[0] for x in wr],k,why]);W.append([x[1] for x in wr])
j=lambda o:json.dumps(o,ensure_ascii=False);P={k:pic(k) for k in dict.fromkeys(x[1] for x in D)}
s=s[:s.index('const D=')]+'const D='+j(D)+';\nconst W='+j(W)+';\nconst PIC='+j(P)+';\n'+s[s.index("const $=i=>"):]
s,c=re.subn(r"\+\(\+D\[list\[p\]\]\[1\]\+1\)","+({none:1,mol:1,drop:1,smoke:1,two0:2,two180:2,whole:2}[D[list[p]][1]]||3)",s);assert c==1
hb=pic('mol');s,c=re.subn(r'(#home\{.*?url\()data:[^)]*\)',lambda m:m[1]+hb+')',s,count=1,flags=re.S);assert c
s=s.replace('What Is Scattering of Light?',T['title']).replace('What_Is_Scattering_Worksheet',T['file']).replace('Scattering_with_Waves_3D_Offline','Scattering_Lab_Offline').replace('whatis-','lab-')
open(R+T['file']+'.html','w').write(s);sp.check_call(['convert',O+'share.png','-quality','85',R+T['file']+'.jpg']);sp.check_call(['cp',R+T['file']+'.jpg',R+'../offline-simulations/Scattering_Lab.jpg']);print(n,len(s),[D[i][4] for i in range(n)])
