# Joins the older scattering worksheets to the Scattering Lab: "Try it" opens the right Lab screen, and the
# pictures of the old simulations become pictures of the Lab.
# Run once on worksheets that still use the old simulations: node shots_lab.cjs DIR && python3 use_lab.py DIR
import re,json,base64,subprocess as sp,sys
O=sys.argv[1]+'/';R='../'
def pic(k):
    sp.check_call(['convert',O+k+'.png','-resize','900x','-quality','82',O+k+'.jpg']);return 'data:image/jpeg;base64,'+base64.b64encode(open(O+k+'.jpg','rb').read()).decode()
mol,smoke,drop='1&d=0.3&on=1','1&d=500&on=1','1&d=10000&on=1';two='2&ne=2&sp=140';sky,noon,sunset='3&h=60','3&h=80','3&h=1';white,dark,noair='3&h=60&cl=15','3&h=60&cl=95','3&h=60&air=0'
LAB={
 'What_Is_Scattering':{5:'1&wl=550&part=0&on=1',8:'1&part=0&on=1',10:'1&part=0&on=1',13:mol,18:mol,22:smoke,23:drop,25:smoke},
 'Sky_Clouds_and_Red_Sun':{26:noair,28:sky,29:sky,30:noon,31:sunset,32:sunset,33:sunset,34:white,35:white,36:dark,37:dark},
 'Scattering_of_Light':{'2':smoke,'3':'1&part=0&on=1','3.1':'1&wl=680&part=0&on=1','3.2':mol,'4':smoke,'5':sky,'6':sunset,'7':dark},
 'How_Light_Is_Scattered':{0:'2&ne=1',1:two,2:mol,3:'2&ne=44&sp=500',4:drop},
 'Red_Sun_at_Sunset':{0:'1&part=0&on=1',1:mol,2:sunset}}
src=open(R+'Scattering_of_Light_Worksheet.html').read();prism=json.loads('"'+re.search(r'"3": "(data:[^"]*)"',src)[1]+'"')
NEW={'Scattering_of_Light':{'2':pic('smoke'),'4':pic('smoke')},'How_Light_Is_Scattered':{'1':pic('two0'),'3':pic('whole')},'Red_Sun_at_Sunset':{'0':prism,'1':pic('mol'),'2':pic('sun')}}
OLD=['Scattering_with_Waves_3D','Scattering_of_Light','Particle_Size_and_Scattering','Why_Sun_Looks_Red_at_Sunset']
for f,m in LAB.items():
    p=R+f+'_Worksheet.html';s=open(p).read()
    s,c=re.subn(r"\$\('try'\)\.onclick=.*?(?=\$\('shut'\)\.onclick)",lambda _:"const LAB="+json.dumps({str(k):v for k,v in m.items()})+";$('try').onclick=()=>{const f=document.createElement('iframe');f.title='Scattering Lab';f.allow='fullscreen';f.src=SIM+'#'+LAB[D[list[p]][1]];$('fr').replaceChildren(f);$('dlg').showModal()};",s,count=1,flags=re.S);assert c==1,f
    s=re.sub(r'offline-simulations/(%s)_Offline'%'|'.join(OLD),'offline-simulations/Scattering_Lab_Offline',s)
    s=s.replace('Try it in the 3D simulation','Try it in the Scattering Lab').replace('Try it in the simulation','Try it in the Scattering Lab')
    for k,v in NEW.get(f,{}).items():
        s,c=re.subn(r'("%s": ")data:[^"]*'%re.escape(k),lambda x:x[1]+v,s,count=1);assert c==1,(f,k)
    open(p,'w').write(s);print(f,len(s))
