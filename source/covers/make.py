import json,re,os
lib=open(os.path.expanduser('~/Desktop/aicol-planning/seo/drafts/photos/covers/dotted/source/lib.js')).read()
# object in the middle, dots in the colours of the website
lib=lib.replace("vec3(uv-vec2(.80,.0),-3.6)","vec3(uv,-3.9)").replace("ce-vec2(.80,.02)","ce-vec2(0.,.02)")
lib=lib.replace("vec3 c=vec3(.955,.955,.965);","vec3 c=mix(vec3(.030,.165,.52),vec3(.006,.034,.115),smoothstep(.1,2.1,length(uv-vec2(-.1,.15))));")
lib=lib.replace('vec3(-.5,.75,.65)','vec3(-.42,.62,.85)').replace('float df=.34','float df=.42').replace('vec3(.86,.87,.89)','vec3(.95,.96,.98)')
BLU=[.03,.20,.80];ORG=[.98,.32,.03];DOT=[.16,.46,.95]
S={'inference':(BLU,ORG,'''vec2 map(vec3 p){p.yz=rot(.14)*p.yz;p.xz=rot(-.50)*p.xz;QW=p;p.x+=.22;p.y-=.02;vec2 d=vec2(max(bx(p,vec3(1.12,1.66,.80),.08),-bx(p-vec3(0,0,.80),vec3(.98,1.52,.12),.02)),5.);
float h=.505;float i=clamp(floor((p.y+1.515)/h),0.,5.);vec3 q=p-vec3(0,-1.515+(i+.5)*h,.75);d=U(d,bx(q,vec3(.95,.217,.09),.03),i==4.?4.:6.);
float s=clamp(floor((q.x+.10)/.125+.5),0.,7.);d=U(d,bx(q-vec3(-.10+s*.125,0,.085),vec3(.033,.135,.02),.012),9.);d=U(d,length(q-vec3(-.76,.09,.09))-.045,11.);d=U(d,length(q-vec3(-.60,.09,.09))-.045,mod(i,2.)<.5?11.:8.);d=U(d,bx(q-vec3(-.55,-.09,.085),vec3(.25,.034,.02),.012),2.);
vec3 k=p-vec3(.62,-.86,1.22);k.xz=rot(.16)*k.xz;d=U(d,bx(k,vec3(.70,.56,.24),.13),3.);d=U(d,cz(k-vec3(0,.08,.24),.135,.03,.01),1.);d=U(d,bx(k-vec3(0,-.13,.24),vec3(.052,.17,.03),.01),1.);
vec3 u=k-vec3(0,.50,0);float sh=length(vec2(length(vec2(u.x,max(u.y-.32,0.)))-.42,u.z))-.105;sh=max(sh,-u.y-.05);d=U(d,sh,2.);return vec2(d.x*.88,d.y);}'''),
'memory':(ORG,BLU,'''vec2 map(vec3 p){p.yz=rot(.40)*p.yz;p.xz=rot(-.48)*p.xz;p/=.97;QW=p;p.y+=.17;
float b=bx(p-vec3(0,-.30,0),vec3(1.42,.80,1.06),.09);b=max(b,-bx(p-vec3(0,.20,0),vec3(1.29,1.10,.93),.04));vec2 d=vec2(b,4.);
d=U(d,bx(p-vec3(0,-.36,1.07),vec3(.52,.21,.035),.03),2.);d=U(d,bx(p-vec3(0,-.36,1.10),vec3(.45,.145,.02),.01),5.);d=U(d,tz((p-vec3(0,-.80,1.10)),.12,.035),2.);
for(int i=0;i<7;i++){float f=float(i);vec3 c=p-vec3(0,.02,-.78+f*.255);c.yz=rot(-.07)*c.yz;float up=i==3?.62:.30-.035*f;float m=5.;d=U(d,bx(c-vec3(0,up-.10,0),vec3(1.20,.72,.026),.02),m);
float tx=-.80+mod(f*2.,5.)*.40;float tm=i==3?3.:(mod(f,3.)<.5?8.:(mod(f,3.)<1.5?1.:4.));d=U(d,bx(c-vec3(tx,up+.70,0),vec3(.27,.17,.030),.03),tm);
if(i==3){d=U(d,bx(c-vec3(-.25,up+.42,.03),vec3(.72,.030,.012),.008),6.);d=U(d,bx(c-vec3(-.45,up+.30,.03),vec3(.52,.030,.012),.008),9.);}}
return vec2(d.x*.80,d.y);}'''),
'rl':(BLU,ORG,'''vec2 map(vec3 p){p.yz=rot(.16)*p.yz;p.xz=rot(-.44)*p.xz;QW=p;p.y+=.06;vec2 d=vec2(bx(p,vec3(1.22,1.62,.10),.09),4.);
d=U(d,bx(p-vec3(0,-.10,.13),vec3(1.05,1.38,.035),.02),5.);d=U(d,bx(p-vec3(0,1.44,.20),vec3(.46,.17,.10),.05),2.);d=U(d,tz(p-vec3(0,1.66,.17),.15,.045),2.);
d=U(d,bx(p-vec3(-.42,.86,.18),vec3(.44,.060,.02),.012),6.);
for(int i=0;i<4;i++){float y=.50-float(i)*.27;d=U(d,bx(p-vec3(-.34+(mod(float(i),2.)<.5?0.:-.09),y,.18),vec3(.52-(mod(float(i),2.)<.5?0.:.09),.036,.016),.012),9.);d=U(d,bx(p-vec3(.68,y,.18),vec3(.20,.036,.016),.012),9.);}
d=U(d,bx(p-vec3(-.02,-.60,.18),vec3(.88,.014,.014),.008),6.);d=U(d,bx(p-vec3(-.58,-.86,.18),vec3(.28,.055,.02),.012),6.);
vec3 s=p-vec3(.80,-.98,.36);s.xz=rot(.10)*s.xz;d=U(d,cz(s,.62,.13,.06),8.);d=U(d,tz(s-vec3(0,0,.13),.50,.022),5.);d=U(d,cap(s,vec3(-.24,-.01,.16),vec3(-.06,-.20,.16),.068),5.);d=U(d,cap(s,vec3(-.06,-.20,.16),vec3(.27,.20,.16),.068),5.);return vec2(d.x*.85,d.y);}''')}
for n,(a,b,body) in S.items():
    open(n+'.html','w').write('<!doctype html><meta charset=utf-8><style>html,body{margin:0;overflow:hidden}canvas{width:100vw;height:100vh;display:block}</style><canvas id=c></canvas><script>'+lib+'</script><script>const q=new URLSearchParams(location.search),W=+q.get("w");draw('+json.dumps(body)+','+json.dumps(a)+','+json.dumps(b)+','+json.dumps(DOT)+',W,W*10/16,+q.get("aa"))</script>')
