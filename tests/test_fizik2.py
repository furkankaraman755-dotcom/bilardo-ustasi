"""surum-90/92 fizik: çarpışma çizgisi = bant iç kenarı, bant e(v) referans video ölçümü (yavaş 0.43 → sert 0.92, paralel ≥ dik), yumuşak çene, top-top 0.95 ve stop atış,
kayma → yuvarlanma → durma (sürünme yok), sabit alt adım (tunneling yok, banda giren top dışarı itilir), debug modu kapalı."""
from conftest import no_errors

H = r"""
window._solo=(ids)=>{startGame('2p');for(const b of balls)if(b.id&&!(ids||[]).includes(b.id)){b.pot=true;b.x=-999;b.y=-999;}};
window._set=(b,x,y,vx,vy,roll)=>{b.x=x;b.y=y;b.vx=vx;b.vy=vy;b.wx=roll?vx:0;b.wy=roll?vy:0;b.wz=0;b.cush=0;};
0;"""

def test_bant_katsayilari_ve_cene(game):
    g = game(); g.login(); g.js(H)
    r = g.js(r"""(()=>{const o={};const hit=(x,y,vx,vy)=>{_solo();_set(cue,x,y,vx,vy,true);let vb=null;for(let n=0;n<400;n++){for(let i=0;i<NSUB;i++){const c0=cue.cush,v0=[cue.vx,cue.vy];physStep(1/NSUB);if(cue.cush>c0)return {vin:v0,vout:[cue.vx,cue.vy],x:cue.x,y:cue.y};}friction();}return null;};
      let h=hit(200,190,0,-8);o.dik=[-h.vout[1]/h.vin[1],h.vout[0],+h.y.toFixed(4),cushEn(h.vin[1])];  /* dik: e(v) referans video eğrisi, merkez tam R'de */
      o.ev=[2,10,20,40,65].map(v=>+cushEn(v*2*R/60).toFixed(3));                                        /* surum-92: hız (D/s) → dik e */
      for(const [vt,vn] of [[9,-1.2],[2,-1],[12,-12]]){h=hit(150,R+20,vt,vn);const tx=1,ty=0;
        (o.yat=o.yat||[]).push([Math.abs(h.vout[0]/h.vin[0]),Math.abs(h.vout[1]/h.vin[1]),Math.atan2(Math.abs(h.vout[1]),Math.abs(h.vout[0]))<=Math.atan2(Math.abs(h.vin[1]),Math.abs(h.vin[0]))+1e-9]);}
      /* çene: köşe cebinin üst çenesine dik gelen top (çene normali boyunca) */
      const N=CUSHN[6],sg=CUSH[6],mx=(sg[0]+sg[2])/2,my=(sg[1]+sg[3])/2;h=hit(mx+N.nx*15,my+N.ny*15,-N.nx*6,-N.ny*6);
      o.cene=h?[Math.hypot(...h.vout)/Math.hypot(...h.vin),h.vout[0]*N.nx+h.vout[1]*N.ny>0]:null;
      return o;})()""")
    assert abs(r['dik'][0] - r['dik'][3]) < 0.005 and abs(r['dik'][1]) < 1e-9 and abs(r['dik'][2] - 11.75) < 1e-3, r
    e = r['ev']                                                   # surum-92 (referans video ölçümü): yavaş topta ölü, sert topta canlı
    assert 0.4 <= e[0] < 0.5 and e[0] < e[1] < e[2] < e[3] < e[4] <= 0.92 and 0.6 < e[2] < 0.72, r
    for et, en, flat in r['yat']:                                 # paralel ≥ dik, en çok 0.95; çıkış açısı hiç dikleşmez
        assert en - 1e-9 <= et <= 0.9501 and flat, r
    assert r['cene'] and abs(r['cene'][0] - 0.6) < 0.02 and r['cene'][1], r      # çene ayrı, yumuşak, doğru yöne
    no_errors(g)


def test_yan_falso_sadece_bantta(game):
    """Yan falso: düz giden topun yolunu değiştirmez ve topa çarpınca beyazı yana atmaz; yalnızca bant temasında paralel hıza etki eder."""
    g = game(); g.login(); g.js(H)
    r = g.js(r"""(()=>{const o={};for(const sx of [0,1]){_solo([1]);const t=balls.find(b=>b.id===1);t.x=500;t.y=190;cue.x=200;cue.y=190;
        Object.assign(cue,strikeState(pw2v(50),0,sx,0,0,1));firstHit=null;let hitY=null;
        for(let n=0;n<600;n++){stepFrame();if(firstHit!==null&&hitY===null)hitY=cue.y;}
        o['s'+sx]=[+(hitY-190).toFixed(6),+(t.y-190).toFixed(4)];}
      return o;})()""")
    assert r['s0'] == r['s1'], r        # yan falso düz yolda ve top temasında etkisiz
    no_errors(g)


def test_top_top_095_ve_stop_atis(game):
    g = game(); g.login(); g.js(H)
    r = g.js(r"""(()=>{_solo([1]);const t=balls.find(b=>b.id===1);_set(t,300,190,0,0,false);_set(cue,300-2*R-.5,190,10,0,false);  /* kayan (falsosuz) beyaz, tam vuruş */
      let k=0;while(k<NSUB*3&&!(t.vx>0)){physStep(1/NSUB);k++;}const after=[cue.vx,t.vx];t.pot=true;t.x=t.y=-999;t.vx=t.vy=0; /* surum-112: darbe anındaki hız (kayma 4 kat hızlı); hedef banttan dönüp beyaza çarpmasın */
      let n=0;while(n<3000&&stepFrame())n++;
      return {BALL_E,after,cueMove:cue.x-(300-2*R-.5)};})()""")
    assert r['BALL_E'] == 0.95
    v0 = 10
    assert abs(r['after'][1] / v0 - 0.975) < 0.02 and abs(r['after'][0]) < 0.4, r   # kütleler eşit: hız aktarılır
    assert r['cueMove'] < 2 * 11.75, r                                              # stop atış: beyaz yerinde kalır
    no_errors(g)


def test_kayma_yuvarlanma_durma(game):
    g = game(); g.login(); g.js(H)
    r = g.js(r"""(()=>{_solo();_set(cue,80,190,7,0,false);let n=0,rollAt=null,slow=null;
      while(n<4000&&stepFrame()){n++;if(rollAt===null&&Math.abs(cue.vx-cue.wx)<.02)rollAt=n;if(slow===null&&Math.hypot(cue.vx,cue.vy)<.5)slow=n;}
      return {MU_S,ROLL_RES,rollAt,slow,stop:n,v:Math.hypot(cue.vx,cue.vy)};})()""")
    assert r['MU_S'] > r['ROLL_RES'] * 3, r          # kayma sürtünmesi > yuvarlanma
    assert r['rollAt'] and r['rollAt'] > 10, r        # önce kayar, sonra yuvarlanır
    assert r['stop'] - r['slow'] < 80, r              # çok yavaşlayınca ~1 sn içinde durur (sürünme yok)
    assert r['v'] == 0, r
    no_errors(g)


def test_tunneling_yok_ve_bant_icinden_itme(game):
    g = game(); g.login(); g.js(H)
    r = g.js(r"""(()=>{const o={out:0,pass:0};
      for(const a of [-90,-60,-30,-10,10,45,90,135,170,200,250]){_solo([1]);const t=balls.find(b=>b.id===1);t.x=420;t.y=150;
        const r_=a*Math.PI/180;_set(cue,300,190,Math.cos(r_)*MAXV*1.2,Math.sin(r_)*MAXV*1.2,false);
        for(let n=0;n<400&&!cue.pot;n++){for(let i=0;i<NSUB;i++){physStep(1/NSUB);
          if(!cue.pot&&(cue.x<R-1e-6||cue.x>TW-R+1e-6||cue.y<R-1e-6||cue.y>TH-R+1e-6)){const inMouth=POCKETS.some(p=>Math.hypot(cue.x-p.x,cue.y-p.y)<p.r+R*2.2);if(!inMouth)o.out++;}
          if(!t.pot&&Math.hypot(cue.x-t.x,cue.y-t.y)<2*R-0.6)o.pass++;}if(!friction())break;}}
      /* bandın içine (merkez çizginin ötesine) konmuş top: tek alt adımda masaya doğru dışarı itilir */
      _solo();_set(cue,200,-4,0,0,false);physStep(1/NSUB);o.push=[+cue.x.toFixed(3),+cue.y.toFixed(4)];
      _solo();_set(cue,TW+3,250,1,0,false);physStep(1/NSUB);o.push2=[+cue.x.toFixed(4),+cue.y.toFixed(3)];
      o.sub=MAXV/NSUB;return o;})()""")
    assert r['out'] == 0 and r['pass'] == 0, r
    assert r['push'] == [200, 11.75] and abs(r['push2'][0] - (760 - 11.75)) < 1e-3, r
    assert r['sub'] < 11.75 / 4, r
    no_errors(g)


def test_bant_debug_kapali_ve_calisiyor(game):
    g = game(); g.login()
    r = g.js(r"""(()=>{startGame('2p');const off=BANT_DEBUG;BANT_DEBUG=true;draw();BANT_DEBUG=false;draw();
      /* çizim ve fizik aynı çizgi: drawCushions CUSH'u çizer; normaller masaya/cebe bakar */
      const ok=CUSHN.slice(0,6).every((N,i)=>{const s=CUSH[i];return (TW/2-s[0])*N.nx+(TH/2-s[1])*N.ny>0;});
      return [off,ok,typeof drawBantDebug];})()""")
    assert r == [False, True, 'function'], r
    no_errors(g)
