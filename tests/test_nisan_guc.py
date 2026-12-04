"""surum-100: nişan (rehber) çizgileri güçten bağımsız — güç 0→100→0 çekilirken ana çizgi, hayalet top, hedef topun çizgisi ve
beyazın sapma çizgisi piksel piksel aynı yerde kalır; sadece açı ve falso/ıstaka açısı değiştirir. Güç yalnız atış hızını belirler."""
from conftest import no_errors

REC = r'''()=>{startGame('2p',null,{kind:'2p',game:'8'});const t=balls.find(b=>b.id===3);for(const b of balls)if(b.id&&b.id!==3){b.pot=true;b.x=-999;}
 t.x=TW*.55;t.y=TH*.42;cue.x=TW*.3;cue.y=TH*.6;turn=0;ballInHand=false;moving=false;over=false;aim=aimDraw=Math.atan2(t.y-cue.y+8,t.x-cue.x);
 spinX=0;spinY=.6;cueElev=0;const pn=performance.now;performance.now=()=>1000;
 const rec=()=>{const L=[],o={};for(const k of ['moveTo','lineTo','arc']){o[k]=ctx[k];ctx[k]=function(...a){L.push(k+':'+a.slice(0,3).map(v=>(+v).toFixed(4)).join(','));return o[k].apply(this,a);};}
   try{drawAim();}finally{for(const k in o)ctx[k]=o[k];}return L.join(';');};
 const seq=[0,1,10,25,50,67,75,90,100,75,50,25,1,0],outs=seq.map(p=>{power=p;return rec();});
 power=50;spinX=.8;const sp=rec();spinX=0;spinY=-.8;const sp2=rec();spinY=.6;
 cueElev=30;const cv=[0,40,100].map(p=>{power=p;return rec();});cueElev=0;
 aim=aimDraw+=.05;power=50;const ang=rec();
 performance.now=pn;
 const spd=pw=>{startGame('2p',null,{kind:'2p',game:'8'});for(const b of balls)if(b.id){b.pot=true;b.x=-999;}cue.x=TW*.3;cue.y=TH/2;aim=0;power=pw;spinX=spinY=0;cueElev=0;ballInHand=false;shoot();
   for(let i=0;i<4000&&!(Math.hypot(cue.vx,cue.vy)>0);i++)stepFrame();const v=Math.hypot(cue.vx,cue.vy);moving=false;return v;};
 return {same:outs.every(x=>x===outs[0]),n:outs[0].split(';').length,spin:sp2!==outs[0],curve:cv.every(x=>x===cv[0])&&cv[0]!==outs[0],ang:ang!==outs[0],v20:spd(20),v100:spd(100)};}'''


def test_cizgiler_guce_bagli_degil(game):
    g = game(seed=7); g.login()
    r = g.js(REC)
    assert r['n'] > 20, r                       # çizim gerçekten kaydedildi (çizgiler + hayalet top + sapma)
    assert r['same'], r                          # güç 0→100→0: hiçbir koordinat değişmedi
    assert r['curve'], r                         # kalkık ıstakada (kavisli yol) da aynı
    assert r['spin'] and r['ang'], r             # falso ve açı değişince çizgi değişir (normal)
    assert r['v100'] > r['v20'] * 2, r           # güç yine atış hızını belirliyor
    no_errors(g)


def test_rehber_kodunda_guc_yok(game):
    g = game()
    r = g.js(r"""(()=>{const src=[curveGuide,predictCue,aimTrace,drawAim,calcAimGuide].map(f=>String(f));return src.map(s=>/\bpower\b/.test(s));})()""")
    assert r == [False] * 5, r
    no_errors(g)
