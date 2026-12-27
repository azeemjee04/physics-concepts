# makes the two worksheets of the two videos from the "How Light Is Scattered" page
import re,json,base64,random,subprocess as sp,glob,sys
sys.path.insert(0,'.');from questions_two_videos import T
R='../';S=open(R+'How_Light_Is_Scattered_Worksheet.html').read()
IDX={'wave':5,'lam':8,'free':10,'mol':13,'blue':18,'red':18,'smoke':22,'drop':23,'cmp':25,'sky:1':26,'sky:3':28,'sky:4':28,'sky:5':29,'earth:1':30,'earth:2':31,'earth:3':32,'redsun:1':33,'cloud:1':34,'cloud:2':35,'cloud:3':36,'cloud:4':37}
b64=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
HOME={'whatis':23,'why':28}
for k,t in T.items():
    Q=t['Q'];n=len(Q);r=random.Random('v3-'+k);pos=[i%4 for i in range(n)]
    while True:
        r.shuffle(pos)
        if all(not(pos[i]==pos[i+1]==pos[i+2]) for i in range(n-2)):break
    D=[];W=[];st=[]
    for (c,p,q,a,why,wr),s in zip(Q,pos):
        wr=wr[:];r.shuffle(wr);wr.insert(s,(a,''));assert len(wr)==4 and len({x[0] for x in wr})==4
        D.append([c,str(IDX[p]),q,[x[0] for x in wr],s,why]);W.append([x[1] for x in wr]);st.append(IDX[p])
    pics={}
    for i in sorted(set(st)):
        g=glob.glob(f's_{(30 if i==26 else i):02d}_*.png')[0];sp.check_call(['convert',g,'-crop','1280x560+0+72','+repage','-resize','900x','-quality','82',f'{k}{i}.jpg']);pics[str(i)]=b64(f'{k}{i}.jpg')
    s=S;j=lambda o:json.dumps(o,ensure_ascii=False)
    i0=re.search(r'const D=',s).start();i1=s.index('const STEP=');s=s[:i0]+'const D='+j(D)+';\nconst W='+j(W)+';\n'+s[i1:]
    i0=s.index('const STEP=');i1=s.index("const $=i=>");s=s[:i0]+'const PIC='+j({x:pics[x] for x in {str(q) for q in st}})+';\n'+s[i1:]
    hb=f'{k}h.jpg';sp.check_call(['convert',glob.glob(f's_{HOME[k]:02d}_*.png')[0],'-crop','1280x468+0+164' if k=='whatis' else '1280x560+0+72','+repage','-resize','900x','-quality','82',hb]);s=re.sub(r'(#home\{.*?url\()data:[^)]*\)[^#]*#050b18',lambda m:m[1]+b64(hb)+') 100% 50%/62% auto no-repeat #050b18',s,count=1,flags=re.S)
    s,c=re.subn(r"f\.src=SIM;const st=STEP.*?(?=\$\('fr'\)|\$\('dlg'\))","f.src=SIM+'#'+(+D[list[p]][1]+1);",s,count=1,flags=re.S);assert c
    s=s.replace('How Light Is Scattered',t['title']).replace('How_Light_Is_Scattered_Worksheet',t['file']).replace('Particle_Size_and_Scattering_Offline','Scattering_with_Waves_3D_Offline').replace('light-quiz-1',k+'-quiz-1').replace('light-mcq-',k+'-mcq-').replace('light-counted-',k+'-counted-').replace('20 interactive MCQs',f'{n} interactive MCQs').replace('20 MCQs',f'{n} MCQs')
    assert 'STEP' not in s;open(R+t['file']+'.html','w').write(s);print(t['file'],n,len(s)//1024,'KB',[pos.count(x) for x in range(4)])
