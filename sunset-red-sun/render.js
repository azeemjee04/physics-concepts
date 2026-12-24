const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const mode=process.argv[2];
(async()=>{const b=await chromium.launch();const pg=async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});await p.goto('file://'+__dirname+'/scene.html');await p.evaluate(()=>Promise.all(['500 20px Inter','600 20px Inter','700 20px Inter','800 20px Inter','20px Nas','400 20px Lexend','600 20px Lexend','700 20px Lexend'].map(f=>document.fonts.load(f,'aاب'))));return p};
const shot=(p,t)=>p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.93).slice(23)},t);
if(mode=='still'){const p=await pg();for(const t of process.argv.slice(3))fs.writeFileSync(`s_${t}.jpg`,Buffer.from(await shot(p,+t),'base64'))}
else{const [a,z,out]=[+process.argv[3],+process.argv[4],process.argv[5]];const p=await pg();const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',out],{stdio:['pipe','inherit','inherit']});
for(let i=a;i<z;i++){if(!f.stdin.write(Buffer.from(await shot(p,i/30),'base64')))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()})();
