/* YEDEK — surum-112 top çizim kodu (index.html 3657-3731), surum-113'te TOP113 ile değiştirildi.
   Kod index.html içinde aynen duruyor; eski görünüme dönmek için oyunda: topGorunum('eski')  (yeni: topGorunum('yeni')),
   ya da kalıcı olarak TOP113 bloğunda TOP113_VARSAYILAN='eski'. */
const glyphCache={},rgbCache={};
function hexRgb(h){if(rgbCache[h])return rgbCache[h];const n=parseInt(h.slice(1),16);return rgbCache[h]=[n>>16&255,n>>8&255,n&255];}
function glyph(id){ // numara için 64×64 alfa haritası
  if(glyphCache[id])return glyphCache[id];
  const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d');
  q.fillStyle='#000';q.font=`900 ${id>9?32:40}px Arial Black,Arial,Helvetica,sans-serif`;q.textAlign='center';q.textBaseline='middle';q.fillText(id,32,34);
  const d=q.getImageData(0,0,64,64).data,a=new Uint8Array(4096);for(let i=0;i<4096;i++)a[i]=d[i*4+3];return glyphCache[id]=a;
}
/* ---- 3B top: piksel başına küre aydınlatması (iki tavan lambası, keskin parlama, çuha yansıması); ışık önbelleğe alınır ---- */
let FELT_RGB=[40,90,170],LIGHT_VER=1;const _LT={};
function setFeltRGB(rgb){if(rgb.join()!==FELT_RGB.join()){FELT_RGB=rgb;LIGHT_VER++;for(const k in _LT)delete _LT[k];}}
function hslRgb(h,s,l){s/=100;l/=100;const k=n=>(n+h/30)%12,a=s*Math.min(l,1-l),f=n=>l-a*Math.max(-1,Math.min(k(n)-3,Math.min(9-k(n),1)));return [Math.round(f(0)*255),Math.round(f(8)*255),Math.round(f(4)*255)];}
function lightLUT(S){
  if(_LT[S])return _LT[S];const n=S*S,mul=new Float32Array(n),ad=new Float32Array(n*3),al=new Float32Array(n),rr=S/2;
  const nz=(x,y,z)=>{const l=Math.hypot(x,y,z);return [x/l,y/l,z/l];},L1=nz(-.42,-.55,.72),L2=nz(.5,-.4,.77),H1=nz(L1[0],L1[1],L1[2]+1),H2=nz(L2[0],L2[1],L2[2]+1),F=FELT_RGB;
  for(let py=0;py<S;py++){const v=(py+.5-rr)/rr;for(let px=0;px<S;px++){const u=(px+.5-rr)/rr,s2=u*u+v*v,i=py*S+px;if(s2>=1)continue;
    const z=Math.sqrt(1-s2),d1=Math.max(0,u*L1[0]+v*L1[1]+z*L1[2]),d2=Math.max(0,u*L2[0]+v*L2[1]+z*L2[2]);
    let m=.34+.7*d1+.18*d2;m*=1-.28*Math.pow(Math.max(0,(Math.sqrt(s2)-.55)/.45),2); // kenarda ortam kararması
    const h1=Math.max(0,u*H1[0]+v*H1[1]+z*H1[2]),h2=Math.max(0,u*H2[0]+v*H2[1]+z*H2[2]);
    const sp=Math.pow(h1,60)*240+Math.pow(h1,10)*26+Math.pow(h2,110)*150+Math.pow(h2,16)*10; // keskin lamba parlaması + yumuşak cila
    const fr=Math.pow(1-z,3),bot=Math.max(0,Math.min(1,(v+.15)/.8)),top=1-bot;
    mul[i]=m;ad[i*3]=sp+F[0]*fr*.6*bot+255*fr*.1*top;ad[i*3+1]=sp+F[1]*fr*.6*bot+255*fr*.1*top;ad[i*3+2]=sp+F[2]*fr*.6*bot+255*fr*.1*top;
    al[i]=Math.min(1,(1-Math.sqrt(s2))*rr*1.6);}}
  return _LT[S]={mul,ad,al};
}
const sstep=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};
/* surum-110 (Furkan): YENİ BEYAZ TOP — fildişi/krem, gövdeye sabit 6 siyah nokta (±x ±y ±z, eşit aralık), nokta çapı = top çapının %12'si.
   Noktalar topun 3B yön matrisiyle (b.M, rotBall) döner: yuvarlanma ve falso okunur; kenarda perspektifle basık elips, arka yüzde çizilmez.
   Sadece beyaz topa: üst-ortada ek parlama + kenarda hafif ek gölgelenme. Bütün odalar/masalar aynı drawBall → ballTex yolunu kullanır. */
const CB_IVORY=[244,237,219],CB_INK=[14,14,18],CB_DOT_R=.12,CB_H=(()=>{const L=[0,-.5,.85],l=Math.hypot(...L),h=[L[0]/l,L[1]/l,L[2]/l+1],hl=Math.hypot(...h);return [h[0]/hl,h[1]/hl,h[2]/hl];})();
function ballTex(b,S){ // topun yön matrisine göre kürenin yüzeyini piksel piksel boya
  const cnv=b._cv||(b._cv=document.createElement('canvas'));if(cnv.width!==S){cnv.width=cnv.height=S;}
  const q=cnv.getContext('2d'),img=q.createImageData(S,S),d=img.data,M=b.M||[1,0,0,0,1,0,0,0,1],LT=lightLUT(S);
  const id=b.id,base=id===0?CB_IVORY:hexRgb(col(id)),W8=[248,246,238],stripe=id>8,gl=id>0?glyph(id):null,rr=S/2,DR=.893; /* surum-109 (referans video): numara dairesi çapın ~%45'i (önce .79 → ~%61); çizgili topun rengi belirgin */
  for(let py=0;py<S;py++){const v=(py+.5-rr)/rr;
    for(let px=0;px<S;px++){const u=(px+.5-rr)/rr,s2=u*u+v*v;if(s2>=1)continue;
      const z=Math.sqrt(1-s2),qx=M[0]*u+M[3]*v+M[6]*z,qy=M[1]*u+M[4]*v+M[7]*z,qz=M[2]*u+M[5]*v+M[8]*z,aw=1.4/(rr*Math.max(z,.22));
      let r=base[0],g=base[1],bl=base[2];
      let mk=1,ex=0;
      if(id===0){ /* surum-110: 6 nokta — en yakın eksene yüzey uzaklığı (yay ≈ sin), kenar yumuşatma ekranda ~1 piksel (z ile basıklık) */
        const mx=Math.max(Math.abs(qx),Math.abs(qy),Math.abs(qz)),dist=Math.sqrt(Math.max(0,1-mx*mx)),ew=.75/(rr*Math.max(z,.18)),t=1-sstep(CB_DOT_R-ew,CB_DOT_R+ew,dist);
        r+=(CB_INK[0]-r)*t;g+=(CB_INK[1]-g)*t;bl+=(CB_INK[2]-bl)*t;
        const hc=Math.max(0,u*CB_H[0]+v*CB_H[1]+z*CB_H[2]);ex=Math.pow(hc,70)*170+Math.pow(hc,9)*16; // üst-orta parlama
        mk=1-.12*Math.pow(Math.max(0,(Math.sqrt(s2)-.6)/.4),2);} // kenarda hafif ek gölgelenme
      else{
        if(stripe){const t=sstep(.5-aw*.5,.5+aw*.5,Math.abs(qy));r+=(W8[0]-r)*t;g+=(W8[1]-g)*t;bl+=(W8[2]-bl)*t;}
        const td=sstep(DR-aw*.35,DR+aw*.35,Math.abs(qz));
        if(td>0){let R2=255,G2=255,B2=250;
          const rad=Math.sqrt(1-DR*DR),sx=qz>0?qx:-qx,fx=(sx/rad*.5+.5)*63,fy=(qy/rad*.5+.5)*63;
          if(fx>=0&&fx<63&&fy>=0&&fy<63){const x0=fx|0,y0=fy|0,ax=fx-x0,ay=fy-y0,o=y0*64+x0;
            const a=((gl[o]*(1-ax)+gl[o+1]*ax)*(1-ay)+(gl[o+64]*(1-ax)+gl[o+65]*ax)*ay)/255;R2=R2*(1-a)+12*a;G2=G2*(1-a)+12*a;B2=B2*(1-a)+12*a;}
          r+=(R2-r)*td;g+=(G2-g)*td;bl+=(B2-bl)*td;}
      }
      const i=py*S+px,o=i*4,m=LT.mul[i];
      d[o]=Math.min(255,r*m*mk+LT.ad[i*3]+ex);d[o+1]=Math.min(255,g*m*mk+LT.ad[i*3+1]+ex);d[o+2]=Math.min(255,bl*m*mk+LT.ad[i*3+2]+ex);d[o+3]=255*LT.al[i];
    }}
  q.putImageData(img,0,0);b._S=S;b._ver=b.rv||0;b._lv=LIGHT_VER;return cnv;
}
function drawBall(b){
  const x=b.x+RAIL,y=b.y+RAIL,c=ctx;
  // gölge
  if(!b.noShadow){
  // iki tavan lambasının yumuşak gölgeleri + topun çuhaya değdiği yerde keskin temas gölgesi
  for(const [ox,oy,a0] of [[.46,.56,.42],[-.34,.48,.2]]){c.save();c.translate(x+R*ox,y+R*oy);c.scale(1.16,.9);const sh=c.createRadialGradient(0,0,R*.1,0,0,R*1.15);sh.addColorStop(0,`rgba(0,0,0,${a0})`);sh.addColorStop(.55,`rgba(0,0,0,${a0*.45})`);sh.addColorStop(1,'rgba(0,0,0,0)');
    c.fillStyle=sh;c.beginPath();c.arc(0,0,R*1.15,0,7);c.fill();c.restore();}
  const cs=c.createRadialGradient(x+R*.06,y+R*.12,0,x+R*.06,y+R*.12,R*.62);cs.addColorStop(0,'rgba(0,0,0,.6)');cs.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=cs;c.beginPath();c.arc(x+R*.06,y+R*.12,R*.62,0,7);c.fill();}
  // dönen yüzey
  const t=c.getTransform(),S=Math.max(8,Math.min(160,Math.round(2*R*Math.hypot(t.a,t.b))));
  const tex=(b._cv&&b._S===S&&b._ver===(b.rv||0)&&b._lv===LIGHT_VER)?b._cv:ballTex(b,S);
  if(b._own){b._own._cv=b._cv;b._own._S=b._S;b._own._ver=b._ver;b._own._lv=b._lv;}
  if(b.alpha!=null){c.save();c.globalAlpha*=b.alpha;} /* surum-110: hayalet top yarı saydam */
  c.drawImage(tex,x-R,y-R,2*R,2*R);
  c.strokeStyle='rgba(0,0,0,.22)';c.lineWidth=.6;c.beginPath();c.arc(x,y,R-.15,0,7);c.stroke();
  if(b.alpha!=null)c.restore();
}
