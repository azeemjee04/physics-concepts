# makes the worksheet of the heart film from the "What Is Scattering" page. Run: python3 build_heart.py FOLDER (FOLDER holds KEY.jpg for every picture of PICS)
import re,json,base64,random,sys
from PIL import Image
from questions_heart import T
R='../';O=sys.argv[1]+'/';s=open(R+'What_Is_Scattering_Worksheet.html').read();Q=T['Q'];n=len(Q);assert n==15;r=random.Random('heart-3');pos=[i%4 for i in range(n)]
while True:
    r.shuffle(pos)
    if all(not(pos[i]==pos[i+1]==pos[i+2]) for i in range(n-2)):break
pic=lambda k:'data:image/jpeg;base64,'+base64.b64encode(open(O+k+'.jpg','rb').read()).decode()
def sub(a,b,c=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b) if c==0 else s.replace(a,b,c)
D=[];W=[]
for (c,p,q,a,why,wr),k in zip(Q,pos):
    wr=wr[:];r.shuffle(wr);wr.insert(k,(a,''));assert len({x[0] for x in wr})==4
    D.append([c,p,q,[x[0] for x in wr],k,why]);W.append([x[1] for x in wr])
j=lambda o:json.dumps(o,ensure_ascii=False);P={k:pic(k) for k in dict.fromkeys(x[1] for x in D)}
s=s[:s.index('const D=')]+'const D='+j(D)+';\nconst W='+j(W)+';\nconst PIC='+j(P)+';\n'+s[s.index("const $=i=>"):]
# the button leads to the same place in the video instead of a simulation
a=s.index('const LAB={');b=s.index("addEventListener('keydown'",a);s=s[:a]+"const AT="+j(T['at'])+";$('try').onclick=()=>open('https://youtu.be/"+T['video']+"?t='+AT[D[list[p]][1]],'_blank','noopener');\n"+s[b:]
s,c=re.subn(r",SIM=location\.protocol[^;]*?,all=",',all=',s,count=1);assert c==1
s,c=re.subn(r'<dialog id="dlg".*?</dialog>\n?','',s,flags=re.S);assert c==1
sub("$('quiz').hidden||$('dlg').open||","$('quiz').hidden||");sub('Try it in the Scattering Lab','Watch this part of the video')
s,c=re.subn(r'(#home\{.*?url\()data:[^)]*\)',lambda m:m[1]+pic('hero')+')',s,count=1,flags=re.S);assert c
sub('#050b18','#1b3744',0)
sub('What Is Scattering of Light?',T['title'],0);sub('What_Is_Scattering_Worksheet',T['file'],0);sub('whatis-',T['key']+'-',0)
sub('<h1>'+T['title']+'</h1><p class="sub">','<h1>'+T['title']+'</h1><p class="sub">')
# on a phone: room for the picture between the button and the credit
sub('#home{background-size:100% auto;background-position:50% 74%}','#home{min-height:max(100%,800px);background-size:100% auto;background-position:50% 57%}')
# licence of the 3D model in the pictures
sub('نظر آئے گی۔</p></footer>','نظر آئے گی۔</p><p style="font-size:14px;flex-basis:100%">3D heart: BodyParts3D, © The Database Center for Life Science, CC BY 4.0. Outer shape of the lungs: HuBMAP Human Reference Atlas, CC BY 4.0. Both changed for this lesson.</p></footer>')
open(R+T['file']+'.html','w').write(s);t=re.sub(r'base64,[A-Za-z0-9+/=]{200,}','',s);assert not re.search(r"SIM\b|\$\('dlg|Scattering",t);print(n,len(s),pos)
