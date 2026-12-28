# After use_lab.py: a picture of the right particle for each particle-size question. big.png = Lab screen 2, whole particle, d 500 nm.
import re,base64,subprocess as sp,sys
O=sys.argv[1]+'/'
def pic(k):
    sp.check_call(['convert',O+k+'.png','-resize','900x','-quality','82',O+k+'.jpg']);return 'data:image/jpeg;base64,'+base64.b64encode(open(O+k+'.jpg','rb').read()).decode()
p='../Scattering_of_Light_Worksheet.html';s=open(p).read()
for q,k in(('An air molecule (d','4m'),('A cloud drop (d','4d')):
    s,c=re.subn(r"(['\"])4\1(,\s*['\"]%s)"%re.escape(q),lambda m:m[1]+k+m[1]+m[2],s);assert c==1,q
s=s.replace('const PIC={','const PIC={"4m": "'+pic('mol')+'", "4d": "'+pic('drop')+'", ',1).replace('const LAB={','const LAB={"4m": "1&d=0.3&on=1", "4d": "1&d=10000&on=1", ',1);open(p,'w').write(s)
p='../How_Light_Is_Scattered_Worksheet.html';s=open(p).read();s,c=re.subn(r'("3": ")data:[^"]*',lambda m:m[1]+pic('big'),s,count=1);assert c==1;open(p,'w').write(s)
