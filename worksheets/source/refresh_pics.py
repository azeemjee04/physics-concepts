# After any change of a Lab: new pictures of it in all worksheets.
# node shots_lab.cjs DIR && node shots_labs.cjs DIR && python3 refresh_pics.py DIR
import re,base64,subprocess as sp,sys
O=sys.argv[1]+'/';same=lambda *k:{x:x for x in k}
M={'Scattering_Lab':same('none','mol','drop','smoke','two0','two180','whole','sun','noair','cloud','noblue'),
'Scattering_of_Light':{'4m':'mol','4d':'drop','2':'smoke','4':'smoke'},'How_Light_Is_Scattered':{'1':'two0','3':'big'},'Red_Sun_at_Sunset':{'1':'mol','2':'sun'},
'Reflection_of_Light':{str(i):f'r{i}' for i in range(4)},'Mirage':{str(i):f'm{i}' for i in range(3)},'Object_Colours':{str(i):f'c{i}' for i in range(5)}}
def pic(k):
    sp.check_call(['convert',O+k+'.png','-resize','900x','-quality','82',O+k+'.jpg']);return 'data:image/jpeg;base64,'+base64.b64encode(open(O+k+'.jpg','rb').read()).decode()
for f,m in M.items():
    p=f'../{f}_Worksheet.html';s=open(p).read()
    for k,v in m.items():
        old=re.search(r'"?\b%s"?: ?"(data:[^"]*)"'%re.escape(k),s[s.index('const PIC='):])[1];s=s.replace(old,pic(v)) # also the copy on the first screen
    open(p,'w').write(s);print(f,len(s))
for a,b in(('share','Scattering_Lab'),*((f'share_{x}',x) for x in('Reflection_of_Light','Mirage','Why_Objects_Have_Colour'))):sp.check_call(['convert',O+a+'.png','-quality','85',f'../../offline-simulations/{b}.jpg'])
