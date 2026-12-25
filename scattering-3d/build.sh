set -e; npx esbuild app.js --bundle --minify --format=iife --loader:.jpg=dataurl --outfile=app.out.js --log-level=error
python3 - <<'P'
import base64
h=open('page.html').read()
for k,f in(('FONT4','lexend-latin-400-normal'),('FONT7','lexend-latin-700-normal'),('FONTN','noto-nastaliq-urdu-arabic-700-normal')):h=h.replace(k,'data:font/woff2;base64,'+base64.b64encode(open(f+'.woff2','rb').read()).decode())
j=open('app.out.js').read().replace('</script','<\\/script');open('Scattering_of_Light_Offline.html','w').write(h.replace('APPJS',j))
P
ls -la Scattering_of_Light_Offline.html
