# Joins the Reflection, Mirage and Colour worksheets to their Labs. Run once: node shots_labs.cjs DIR && python3 use_labs.py DIR
import re,json,base64,subprocess as sp,sys
O=sys.argv[1]+'/';R='../'
def pic(k):
    sp.check_call(['convert',O+k+'.png','-resize','900x','-quality','82',O+k+'.jpg']);return 'data:image/jpeg;base64,'+base64.b64encode(open(O+k+'.jpg','rb').read()).decode()
L={'Reflection_of_Light':('Reflection_of_Light','Reflection Lab',{'0':('1&on=1&i=30','r0'),'1':('2&dist=2','r1'),'2':('3&rot=0','r2'),'3':('4&ro=0','r3')}),
'Mirage':('Mirage','Mirage Lab',{'0':('1&T=70','m0'),'1':('2&th=40','m1'),'2':('3&sea=0','m2')}),
'Object_Colours':('Why_Objects_Have_Colour','Colour Lab',{'0':('1&on=1','c0'),'1':('1&on=1&ob=4','c1'),'2':('1&on=1&ob=2&L=1','c2'),'3':('1&on=1&ob=5','c3'),'4':('3&sun=1','c4')})}
for f,(sim,name,m) in L.items():
    p=R+f+'_Worksheet.html';s=open(p).read()
    if '4' in m:
        s,c=re.subn(r'(["\'])?3\1?(,\s*["\']We feel hotter)',lambda x:(x[1] or '')+'4'+(x[1] or '')+x[2],s,count=1);assert c==1
    s,c=re.subn(r"\$\('try'\)\.onclick=.*?(?=\$\('shut'\)\.onclick)",lambda _:"const LAB="+json.dumps({k:v[0] for k,v in m.items()})+";$('try').onclick=()=>{const f=document.createElement('iframe');f.title='"+name+"';f.allow='fullscreen';f.src=SIM+'#'+LAB[D[list[p]][1]];$('fr').replaceChildren(f);$('dlg').showModal()};",s,count=1,flags=re.S);assert c==1
    i=s.index('const PIC=');j=s.index('\n',i);assert s[j-2:j]=='};' or s[j-1]=='}',s[j-30:j];s=s[:i]+'const PIC='+json.dumps({k:pic(v[1]) for k,v in m.items()})+';'+s[j:]
    s=s.replace('Try it in the simulation','Try it in the '+name).replace('like the letter R in the simulation','like the letter R in the Lab')
    s,c=re.subn(r'(#home\{.*?url\()data:[^)]*\)',lambda x:x[1]+pic(next(iter(m.values()))[1])+')',s,count=1,flags=re.S);assert c==1
    open(p,'w').write(s);sp.check_call(['convert',O+'share_'+sim+'.png','-quality','85',R+'../offline-simulations/'+sim+'.jpg']);print(f,len(s))
