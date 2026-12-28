if(!CanvasRenderingContext2D.prototype.roundRect)CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h,r){r=Math.max(0,Math.min(+r||0,Math.abs(w)/2,Math.abs(h)/2));this.moveTo(x+r,y);this.arcTo(x+w,y,x+w,y+h,r);this.arcTo(x+w,y+h,x,y+h,r);this.arcTo(x,y+h,x,y,r);this.arcTo(x,y,x+w,y,r);this.closePath()}; // iPhones before iOS 16
const $=i=>document.getElementById(i),TAU=Math.PI*2,RAD=Math.PI/180,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t;
const cv=$('c'),X=cv.getContext('2d');let S,t=0,run=true,slow=false,tOn=-1e9,W=1000,H=620,k=1,touched=false;
const lin=v=>Math.round(255*Math.pow(cl(v,0,1),1/2.2)),rgb=(a,o=1)=>`rgba(${a.map(lin)},${o})`;
// ---------- drawing helpers ----------
const nar=()=>W<700,FS=()=>nar()?1.3:1;
function txt(s,x,y,z=18,c='#fff',al='center',bg=0){z*=FS();X.font=`700 ${z}px L,system-ui,sans-serif`;X.textAlign=al;X.textBaseline='middle';const m=X.measureText(s).width,x0=al=='center'?x-m/2:al=='right'?x-m:x;const dx=x0<10?10-x0:x0+m>W-10?W-10-x0-m:0;x+=dx;
 if(bg){X.fillStyle='#071634cc';X.beginPath();X.roundRect(x0+dx-8,y-z*.75,m+16,z*1.5,8);X.fill()}X.fillStyle=c;X.fillText(s,x,y)}
function bg(){const g=X.createRadialGradient(W/2,H/2,40,W/2,H/2,W*.75);g.addColorStop(0,'#16377e');g.addColorStop(1,'#061230');X.fillStyle=g;X.fillRect(0,0,W,H)}
function line(pts,c,lw=2,dash){X.strokeStyle=c;X.lineWidth=lw;X.lineCap='round';X.lineJoin='round';X.setLineDash(dash||[]);X.beginPath();pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.stroke();X.setLineDash([])}
function disc(x,y,r,c,s,lw=2){X.beginPath();X.arc(x,y,r,0,TAU);if(c){X.fillStyle=c;X.fill()}if(s){X.strokeStyle=s;X.lineWidth=lw;X.stroke()}}
// wave that follows any path of points; ph = phase at its start; travels forward when ph falls
function wavePath(p,lam,ph,amp,c,lw=4,al=1,max=1e9,t0=1,t1=1){if(p.length<2||al<.02)return;const cs=[0];for(let i=1;i<p.length;i++)cs[i]=cs[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);const L=Math.min(cs.at(-1),max);if(L<3)return;
 X.globalAlpha=al;X.strokeStyle=c;X.lineWidth=lw;X.lineCap='round';X.lineJoin='round';X.beginPath();let i=1;for(let s=0;;s+=2.5){if(s>L)s=L;while(i<p.length-1&&cs[i]<s)i++;const a=p[i-1],b=p[i],d=cs[i]-cs[i-1]||1,f=(s-cs[i-1])/d,ux=(b[0]-a[0])/d,uy=(b[1]-a[1])/d,e=Math.min(1,t0?s/16:1,t1?(L-s)/16:1),v=amp*e*Math.sin(TAU*s/lam+ph),x=a[0]+ux*f*d-uy*v,y=a[1]+uy*f*d+ux*v;s?X.lineTo(x,y):X.moveTo(x,y);if(s>=L)break}X.stroke();X.globalAlpha=1}
const seg=(x,y,a,L)=>[[x,y],[x+Math.cos(a)*L,y+Math.sin(a)*L]];
function arrow(x,y,a,c,z=11){X.save();X.translate(x,y);X.rotate(a);X.fillStyle=c;X.beginPath();X.moveTo(z,0);X.lineTo(-z*.7,-z*.7);X.lineTo(-z*.7,z*.7);X.fill();X.restore()}
function eye(x,y,a,z=1){X.save();X.translate(x,y);X.rotate(a);X.scale(z,z);disc(0,0,31,'#ffd23f');X.fillStyle='#fff';X.beginPath();X.ellipse(0,0,23,15,Math.PI/2,0,TAU);X.fill();disc(-6,0,9,'#3b2412');disc(-9,-3,3,'#fff');X.restore()}
function lamp(x,y,a,on,z=1){X.save();X.translate(x,y);X.rotate(a);X.scale(z,z);X.fillStyle='#8fa3c8';X.beginPath();X.roundRect(-78,-24,92,48,9);X.fill();X.fillStyle='#c9d5ec';X.beginPath();X.moveTo(12,-24);X.lineTo(46,-44);X.lineTo(46,44);X.lineTo(12,24);X.fill();disc(-36,0,16,on?'#e23a2e':'#13834a');X.strokeStyle='#fff';X.lineWidth=3;X.beginPath();X.arc(-36,1,7,-1,Math.PI+1);X.moveTo(-36,-9);X.lineTo(-36,-1);X.stroke();X.restore()}
function arcA(x,y,r,a0,a1,c,lw=3){X.beginPath();X.arc(x,y,r,a0,a1,a1<a0);X.strokeStyle=c;X.lineWidth=lw;X.stroke()}
function inset(x,y,w,h,title,f){X.save();X.beginPath();X.roundRect(x,y,w,h,12);X.fillStyle='#071634';X.fill();X.save();X.clip();f(x,y,w,h);X.restore();X.strokeStyle='#dce8ff';X.lineWidth=2.5;X.beginPath();X.roundRect(x,y,w,h,12);X.stroke();X.restore();txt(title,x+w/2,y+h+(nar()?20:16),14,'#fff','center',1)}
// ---------- page ----------
let done,ci,upd=[];
const el=(t,o={},...k)=>{const e=Object.assign(document.createElement(t),o);e.append(...k);return e};
function fire(){touched=true;sync()}
function item(o){
 if(o.b){const r=el('div',{className:'r'+(o.sw?' sw':'')});for(const[n,v,c]of o.opts){const b=el('button',{textContent:n});if(c)b.style.borderColor=c;b.onclick=()=>{o.set?o.set(v):S[o.b]=v;fire()};upd.push(()=>b.setAttribute('aria-pressed',o.on?!!o.on(v):S[o.b]==v));r.append(b)}return[r]}
 if(o.r){const out=el('output'),i=el('input',{type:'range',min:o.min,max:o.max,step:o.step||1,id:'r_'+o.r}),l=el('label',{htmlFor:i.id},o.label+' ',out);if(o.c)i.style.accentColor=o.c;i.oninput=()=>{S[o.r]=+i.value;o.did&&o.did();fire()};upd.push(()=>{i.value=S[o.r];const v=o.fmt?o.fmt(S[o.r]):S[o.r];out.textContent=v;i.setAttribute('aria-valuetext',v);if(o.off)i.disabled=!!o.off()});return[l,i]}
 if(o.c){const i=el('input',{type:'checkbox'});i.onchange=()=>{S[o.c]=+i.checked;fire()};upd.push(()=>i.checked=!!S[o.c]);return[el('label',{className:'k'},i,o.label)]}
 if(o.big){const b=el('button',{className:'big'});b.onclick=()=>{S[o.big]=+!S[o.big];if(S[o.big])tOn=t;o.did&&o.did();fire()};upd.push(()=>{const v=!!(o.on?o.on():S[o.big]);b.setAttribute('aria-pressed',v);b.textContent=v?o.yes:o.no});return[b]}
 const p=el('p',{className:'sm'});upd.push(()=>p.innerHTML=typeof o.t=='function'?o.t():o.t);return[p]}
const TB=()=>LAB.tabs[S.tab];
function sync(){upd.forEach(f=>f());document.querySelectorAll('.p').forEach(p=>p.hidden=p.dataset.p!=S.tab);[...$('tabs').children].forEach((b,i)=>b.setAttribute('aria-pressed',i==S.tab));$('tb').className=TB().up?'up':'';check();chd();draw()}
function chd(){const n=S.tab,i=ci[n],C=TB().ch,c=C[i],d=done[n][i],last=n==LAB.tabs.length-1&&i==C.length-1;$('ct').innerHTML=`<b>Challenge ${i+1}:</b> ${c[0]}`+(d?`<br><span class="ok">Shabash! ${c[2]}</span>`:'');$('dots').innerHTML=C.map((_,j)=>`<button data-j="${j}" aria-label="Challenge ${j+1}" class="${done[n][j]?'d':''} ${j==i?'c':''}">${done[n][j]?'✓':j+1}</button>`).join('');$('nx').textContent=i==C.length-1&&!last?'Next screen':'Next';$('nx').disabled=last}
function check(){const n=S.tab,i=ci[n];if(touched&&!done[n][i]&&TB().ch[i][1]()){done[n][i]=1;try{localStorage.setItem(LAB.key,JSON.stringify(done))}catch{}chd()}}
let sharp=Math.min(2,devicePixelRatio||1),tq=0,nq=0;const pace=d=>{if(d>.2||document.hidden){tq=nq=0;return}tq+=d;if(++nq<40)return;if(tq/nq>.026&&sharp>1.2){sharp=Math.max(1.2,sharp-.4);size()}tq=nq=0};
function size(){const r=cv.getBoundingClientRect(),d=sharp;if(!r.width)return;W=r.width<620?600:Math.max(900,Math.min(1100,r.width));k=r.width/W;H=r.height/k;cv.width=r.width*d;cv.height=r.height*d;X.setTransform(d*k,0,0,d*k,0,0);sync()}
function draw(){X.save();TB().draw();X.restore()}
function reset(n){S={...LAB.D0,tab:n};tOn=-1e9;touched=false}
function hs(){const[n,...q]=location.hash.slice(1).split('&');if(!(n>=1&&n<=LAB.tabs.length&&n%1==0))return;reset(n-1);for(const x of q){const[a,v]=x.split('=');if(a!='tab'&&typeof LAB.D0[a]=='number'&&v!==''&&Number.isFinite(+v))S[a]=LAB.lim&&LAB.lim[a]?cl(+v,...LAB.lim[a]):+v}sync()}
function start(){done=LAB.tabs.map(()=>[]);ci=LAB.tabs.map(()=>0);try{const s=JSON.parse(localStorage.getItem(LAB.key));if(Array.isArray(s)&&s.length==done.length)done=s}catch{}
 LAB.tabs.forEach((b,i)=>{$('tabs').append(el('button',{textContent:i+1+'. '+b.name,onclick(){S.tab=i;touched=false;sync()}}));for(const[g,...it]of b.panel){const s=el('section',{className:'p'},el('fieldset',{},el('legend',{textContent:g}),...it.flatMap(item)));s.dataset.p=i;$('panel').append(s)}});
 $('dots').onclick=e=>{const j=e.target.dataset.j;if(j!=null){ci[S.tab]=+j;chd()}};$('nx').onclick=()=>{const n=S.tab;if(ci[n]<TB().ch.length-1){ci[n]++;chd();check()}else{S.tab++;touched=false;sync()}};
 $('pp').onclick=()=>{run=!run;$('pp').textContent=run?'Pause':'Play'};$('slow').onclick=()=>{slow=!slow;$('slow').setAttribute('aria-pressed',slow)};$('rs').onclick=()=>{reset(S.tab);sync()};
 let g=null,p0=null;const pos=e=>{const r=cv.getBoundingClientRect();return[(e.clientX-r.left)/k,(e.clientY-r.top)/k]};
 cv.onpointerdown=e=>{const p=pos(e);g=TB().hit&&TB().hit(...p);if(g){p0=p;cv.setPointerCapture(e.pointerId)}};
 cv.onpointermove=e=>{const p=pos(e);if(g){if(g.move&&(p0==null||Math.hypot(p[0]-p0[0],p[1]-p0[1])>5)){p0=null;g.move(...p);fire()}}else{const h=TB().hit&&TB().hit(...p);cv.style.cursor=h?(h.move?'grab':'pointer'):'default'}};
 cv.onpointerup=()=>{if(g&&g.click&&p0){g.click();fire()}g=null};cv.onpointercancel=()=>g=null;cv.addEventListener('touchstart',e=>{if(g)e.preventDefault()},{passive:false});
 reset(0);hs();addEventListener('hashchange',hs);let last=0;(function loop(n){requestAnimationFrame(loop);const dt=Math.min(.05,(n-last)/1000);if(run&&last)pace((n-last)/1000);last=n;if(run){const d=dt*(slow?.3:1);t+=d;if(TB().tick&&TB().tick(d))sync();else draw()}})(0);
 new ResizeObserver(size).observe($('stage'));if(document.fonts)document.fonts.ready.then(size);size()}
