import * as THREE from 'three';
// tiling 3D noise, 64^3, R = billowy cloud shape, G = finer detail
export function noiseTex(){const N=64,d=new Uint8Array(N*N*N*2);let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const lat=p=>{const a=new Float32Array(p*p*p);for(let i=0;i<a.length;i++)a[i]=rnd();return a};
 const val=(L,p,x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),f=t=>t*t*(3-2*t),u=f(x-X),v=f(y-Y),w=f(z-Z),g=(i,j,k)=>L[((X+i)%p)+((Y+j)%p)*p+((Z+k)%p)*p*p],m=(a,b,t)=>a+(b-a)*t;return m(m(m(g(0,0,0),g(1,0,0),u),m(g(0,1,0),g(1,1,0),u),v),m(m(g(0,0,1),g(1,0,1),u),m(g(0,1,1),g(1,1,1),u),v),w)};
 const O=[[4,.5],[8,.27],[16,.15],[32,.08]].map(([p,a])=>[p,a,lat(p)]),H=[[8,.5],[16,.3],[32,.2]].map(([p,a])=>[p,a,lat(p)]);
 const pts=[];const wc=6;for(let i=0;i<wc*wc*wc;i++)pts.push([rnd(),rnd(),rnd()]);
 const wor=(x,y,z)=>{x*=wc;y*=wc;z*=wc;const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z);let m=9;for(let k=-1;k<2;k++)for(let j=-1;j<2;j++)for(let i=-1;i<2;i++){const a=(X+i+wc)%wc,b=(Y+j+wc)%wc,c=(Z+k+wc)%wc,p=pts[a+b*wc+c*wc*wc],q=(X+i+p[0]-x)**2+(Y+j+p[1]-y)**2+(Z+k+p[2]-z)**2;if(q<m)m=q}return 1-Math.min(1,Math.sqrt(m))};
 let o=0;for(let z=0;z<N;z++)for(let y=0;y<N;y++)for(let x=0;x<N;x++){let a=0,b=0;for(const[p,w,L]of O)a+=w*val(L,p,x*p/N,y*p/N,z*p/N);for(const[p,w,L]of H)b+=w*val(L,p,x*p/N,y*p/N,z*p/N);d[o++]=255*(a*.55+.45*wor(x/N,y/N,z/N));d[o++]=255*b}
 const t=new THREE.Data3DTexture(d,N,N,N);t.format=THREE.RGFormat;t.minFilter=t.magFilter=THREE.LinearFilter;t.wrapS=t.wrapT=t.wrapR=THREE.RepeatWrapping;t.unpackAlignment=1;t.needsUpdate=true;return t}
const FS=`precision highp float;precision highp sampler3D;in vec2 v;out vec4 o;
uniform vec3 sun,sunT,discC;uniform float asp,air,th,cov,time,yaw,pitch,fov,expo,disc;uniform sampler3D nz;uniform int steps;
const float RP=6360.,RA=6430.;const vec3 BR=vec3(5.8,13.5,33.1)*1e-3;const float BM=2.2e-3;const vec3 BO=vec3(.65,1.881,.085)*1e-3;
float ex(vec3 p,vec3 d,float r){float b=dot(p,d),c=dot(p,p)-r*r;return -b+sqrt(max(b*b-c,0.));}
vec3 od(float h){return vec3(exp(-h/8.),exp(-h/1.2),max(0.,1.-abs(h-25.)/15.));}
vec3 atmos(vec3 d){if(air<.001)return vec3(0);d=normalize(vec3(d.x,max(d.y,.004),d.z));vec3 p0=vec3(0,RP+.3,0);float L=ex(p0,d,RA),mu=dot(d,sun);vec3 sr=vec3(0),sm=vec3(0),D=vec3(0);float pt=0.;
 for(int i=0;i<16;i++){float u=(float(i)+1.)/16.;float t=L*u*u,ds=t-pt,m=pt+ds*.5;pt=t;vec3 p=p0+d*m;float h=length(p)-RP;vec3 q=od(h)*ds;D+=q;
  float sL=ex(p,sun,RA);float bb=dot(p,sun);float cc=dot(p,p)-RP*RP;float sh=(bb<0.&&bb*bb-cc>0.)?smoothstep(120.,0.,sqrt(bb*bb-cc)):1.;vec3 E=vec3(0);float pj=0.;for(int j=0;j<6;j++){float w=(float(j)+1.)/6.;float s=sL*w*w,e=s-pj;E+=od(length(p+sun*(pj+e*.5))-RP)*e;pj=s;}
  vec3 T=exp(-(BR*(D.x+E.x)+BM*1.1*(D.y+E.y)+BO*(D.z+E.z)))*sh;sr+=T*q.x;sm+=T*q.y;}
 float g=.78,g2=g*g;float pr=.0597*(1.+mu*mu),pm=.1194*((1.-g2)*(1.+mu*mu))/((2.+g2)*pow(1.+g2-2.*g*mu,1.5));
 vec3 ms=BR*sr*.045+BM*sm*.03;return air*22.*(BR*sr*pr+BM*sm*pm+ms);}
float hash(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}
float B0(){return 1.15;}float HH(){return mix(1.25,3.6,th);}
float dens(vec3 p,bool fine){float h=(p.y-B0())/HH();if(h<0.||h>1.)return 0.;vec3 q=p+vec3(time*.012,0,time*.006);float n=texture(nz,q*mix(vec3(.17,.17,.17),vec3(.10,.13,.10),th)+vec3(.13,.2,.41)).r;float big=texture(nz,vec3(q.x*.031,.3,q.z*.031)+.17).r;
 float pr=smoothstep(0.,.09,h)*smoothstep(1.,mix(.25,.55,th),h);float c=mix(.455,.335,smoothstep(0.,.8,th))+ (1.-cov)*.4;float d=n*.62+big*.38;d=smoothstep(c,c+.2,d*pr+(-.02));if(d<=0.)return 0.;
 float f=texture(nz,q*.62+.3).g;d=d-(1.-f)*mix(.62,.42,th)*(1.-d*.72);if(fine)d-=(1.-texture(nz,q*1.9).g)*.24*(1.-d);return clamp(d*1.35,0.,1.);}
float hg(float m,float g){float g2=g*g;return .0796*(1.-g2)/pow(1.+g2-2.*g*m,1.5);}
vec4 cloud(vec3 d,int N,float j){if(cov<.01||d.y<.02)return vec4(0,0,0,1);float t0=B0()/d.y,t1=(B0()+HH())/d.y;t1=min(t1,t0+9.);if(t0>32.)return vec4(0,0,0,1);float ds=(t1-t0)/float(N),T=1.;vec3 L=vec3(0);float K=mix(9.,19.,th),mu=dot(d,sun);vec3 amb=mix(vec3(.62,.74,.98),vec3(.60,.63,.70),smoothstep(0.,.5,th))*mix(.05,1.,smoothstep(-.05,.35,sun.y))*air+vec3(.02);
 for(int i=0;i<N;i++){vec3 p=d*(t0+ds*(float(i)+j));float a=dens(p,true);if(a>.003){float o2=0.,s=.07;vec3 q=p;for(int k=0;k<5;k++){q+=sun*s;o2+=dens(q,false)*s;s*=1.75;}o2*=K;float ph=0.,A=1.,B=1.,G=.75;for(int k=0;k<4;k++){ph+=A*exp(-o2*B)*mix(hg(mu*1.,G),hg(mu,-.25*G),.3);A*=.62;B*=.34;G*=.5;}
   float h=(p.y-B0())/HH();float up=exp(-(1.-h)*HH()*a*K*.055);vec3 S=sunT*ph*9.*(1.-.5*exp(-o2*2.-a*3.))+amb*(.12+.62*h)*up*.9+sunT*.05*up;float e=exp(-a*K*ds);L+=T*S*(1.-e);T*=e;if(T<.01){T=0.;break;}}}
 float fd=exp(-t0*mix(.055,.028,th));return vec4(L*fd,mix(1.,T,fd));}
float ridge(float a,float f,float s){vec3 q=vec3(a*f+s,s*.37,.5);return texture(nz,q).r*.6+texture(nz,q*2.3).g*.26+texture(nz,q*5.1+.2).g*.14;}
float ad0(vec3 D){return acos(clamp(dot(D,sun),-1.,1.));}
void main(){vec2 p=(v*2.-1.)*vec2(asp,1.)*fov;float cp=cos(pitch),sp=sin(pitch),cy=cos(yaw),sy=sin(yaw);vec3 d=normalize(vec3(p.x,p.y,1.));d=vec3(d.x,d.y*cp+d.z*sp,-d.y*sp+d.z*cp);d=vec3(d.x*cy+d.z*sy,d.y,-d.x*sy+d.z*cy);
 vec3 D=d;float water=0.,dist=0.;if(d.y<0.){water=1.;dist=.0016/max(-d.y,.0009);vec2 w=d.xz/max(-d.y,.004);float a1=texture(nz,vec3(w*.35,time*.03)).g-.5,a2=texture(nz,vec3(w*1.7+time*.04,time*.05)).g-.5,b1=texture(nz,vec3(w.yx*.4+.5,time*.03)).g-.5,b2=texture(nz,vec3(w.yx*1.9,time*.05+.5)).g-.5;float k=.075*smoothstep(.0,.16,-d.y)+.006;vec3 n=normalize(vec3((a1+a2)*k,1.,(b1+b2)*k*1.6));D=reflect(d,n);D.y=abs(D.y)+.002;}
 float az=atan(D.x,D.z),e=asin(clamp(D.y,-1.,1.));vec3 sky=atmos(D);
 vec3 hor=sky;float mu=dot(D,sun);vec3 col=sky;float vis=1.;
 if(air<.99){vec3 g=floor(D*260.);float st=step(.9965,fract(sin(dot(g,vec3(12.9,78.2,37.7)))*43758.5));col+=(1.-air)*st*vec3(.8,.85,1.)*1.6*step(.03,D.y);}
 vec4 c=cloud(D,water>.5?steps/3:steps,hash(gl_FragCoord.xy+fract(time)*0.));col=col*c.a+c.rgb;vis*=c.a*(1.-cov*smoothstep(.3,.6,th));
 vec3 aSky=mix(vec3(.25,.3,.4),vec3(.35,.55,1.),air)*mix(.06,.8,smoothstep(-.05,.5,sun.y))*mix(.15,1.,air);float vd=min(abs(az-.32),abs(az+.32));float gap=mix(.10,1.,smoothstep(.03,.34,vd));float lit=mix(1.,.16,cov*smoothstep(.2,.9,th));
 for(int i=0;i<3;i++){float f=float(i),a=mix(.36,.10,f/2.),h=.008+gap*a*max(0.,ridge(az,mix(.62,1.1,f/2.),f*3.7+.4)-.27)*1.55;if(e<h){float y=(h-e);vec3 q=vec3(az*3.2+f,e*7.,f*.3);float r=texture(nz,q).r*.5+texture(nz,q*3.1).g*.3+texture(nz,q*9.).g*.2;float r2=texture(nz,q+vec3(.03*sign(sun.x+.001),.05,0.)).r*.5+texture(nz,q*3.1+vec3(.05,.07,0.)).g*.3+texture(nz,q*9.+.06).g*.2;float sl=clamp(.5+(r-r2)*3.4,0.,1.);
   vec3 base=f<.5?mix(vec3(.20,.19,.20),vec3(.85,.88,.95),smoothstep(.35,.60,r+.9*(e-.075))*smoothstep(.055,.10,e)):f<1.5?mix(vec3(.07,.13,.05),vec3(.17,.20,.08),r):mix(vec3(.03,.10,.025),vec3(.12,.21,.05),r);
   vec3 m=base*(sunT*sl*2.6*lit*max(.15,sun.y+.25)+aSky*1.1*mix(1.,.45,cov*th));float hz=mix(.40,.08,f/2.)*air;m=mix(m,atmos(normalize(vec3(D.x,.03,D.z)))*mix(1.,.5,cov*th),hz);col=m;vis=0.;}}
 if(water>.5){float F=mix(.30,1.,pow(1.-clamp(-d.y*2.2,0.,1.),3.));col=col*F+vec3(.004,.035,.05)*(aSky*2.+sunT*.6*lit)*(1.-F);}
 {float lo=smoothstep(.20,.0,sun.y)*air;col*=mix(vec3(1),vec3(1.22,.80,.74),lo*(.35+.65*smoothstep(1.2,.0,ad0(D))));}col*=expo;float ad=acos(clamp(mu,-1.,1.));float dk=smoothstep(disc,disc*.86,ad)*vis;
 col+=discC*.8*exp(-ad*ad/(disc*disc*mix(2.2,6.,air)))*vis*(water>.5?.4:1.)*mix(.3,1.,air);
 col=(col*(2.51*col+.03))/(col*(2.43*col+.59)+.14);col=pow(clamp(col,0.,1.),vec3(1./2.2));float l=dot(col,vec3(.3,.59,.11));col=clamp(mix(vec3(l),col,1.22),0.,1.);
 {float l=dot(col,vec3(.3,.59,.11));col=max(vec3(0),mix(vec3(l),col,1.+.42*air*smoothstep(.1,.4,sun.y)));}col=mix(col,discC,dk);col+=(hash(gl_FragCoord.xy)-.5)/200.;o=vec4(col,1);}`;
export const trans=e=>{const am=1/(Math.sin(e*Math.PI/180)+.50572*Math.pow(e+6.07995,-1.6364));return{am,rgb:[.041,.097,.185].map(k=>Math.exp(-k*am))}};
export class Land{constructor(){this.nz=noiseTex();const u=this.u={};for(const k of['asp','air','th','cov','time','yaw','pitch','fov','expo','disc'])u[k]={value:0};u.sun={value:new THREE.Vector3()};u.sunT={value:new THREE.Vector3()};u.discC={value:new THREE.Vector3()};u.nz={value:this.nz};u.steps={value:44};
  this.mat=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,uniforms:u,vertexShader:'out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:FS,depthTest:false,depthWrite:false});this.mesh=new THREE.Mesh(new THREE.PlaneGeometry(2,2),this.mat);this.mesh.frustumCulled=false;this.scene=new THREE.Scene();this.scene.add(this.mesh);this.cam=new THREE.Camera();this.p={e:35,az:20,air:1,th:0,cov:0,yaw:0,pitch:.2,fov:.62,t:0}}
 set(o){Object.assign(this.p,o)}
 render(r,target,w,h,o={}){const p={...this.p,...o},u=this.u,R=Math.PI/180,e=p.e,T=trans(Math.max(e,0)).rgb,ip=(xs,ys)=>{let i=0;while(i<xs.length-2&&e>xs[i+1])i++;const k=Math.max(0,Math.min(1,(e-xs[i])/(xs[i+1]-xs[i])));return ys[i]+(ys[i+1]-ys[i])*k};
  u.asp.value=w/h;u.air.value=p.air;u.th.value=p.th;u.cov.value=p.cov;u.time.value=p.t;u.yaw.value=p.yaw;u.pitch.value=p.pitch;u.fov.value=p.fov;u.disc.value=p.disc||.03;u.steps.value=p.steps||44;
  u.expo.value=ip([-1,0,2,6,15,40,90],[1.7,1.45,1.05,.72,.6,.62,.62])*(p.ex||1);u.sun.value.set(Math.sin(p.az*R)*Math.cos(e*R),Math.sin(e*R),Math.cos(p.az*R)*Math.cos(e*R));const a=p.air;u.sunT.value.set(...T.map(q=>1+(q-1)*a));const m=Math.max(...T);u.discC.value.set(...T.map(q=>Math.pow(1+(q/m-1)*a,e<12?1:Math.max(.3,1-(e-12)*.05))));
  r.setRenderTarget(target);r.render(this.scene,this.cam)}}
