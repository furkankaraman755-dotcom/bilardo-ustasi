"""surum-110 (Furkan) fizik düzeltmeleri: tam güç 3,0 masa boyu/sn · köşe ağzı 1,75 top çapı (orta ağız 2,0 aynı) ·
banda paralel hız %90 korunur (dik katsayı aynı) · çene teması tek kez işlenir (aynı temas iki kez sektirmez)."""
import math
from conftest import no_errors


def test_cep_agizlari(game):
    g = game(); g.login()
    r = g.js("""(()=>{const D=2*R,cor=[],mid=[];
      /* köşe: üst banttaki ve yan banttaki çene uçları (CUSH 0..5 düz bantların köşe uçları) */
      cor.push(Math.hypot(CUSH[0][0]-CUSH[4][0],CUSH[0][1]-CUSH[4][1])/D, Math.hypot(CUSH[1][2]-CUSH[5][0],CUSH[1][3]-CUSH[5][1])/D,
               Math.hypot(CUSH[2][0]-CUSH[4][2],CUSH[2][1]-CUSH[4][3])/D, Math.hypot(CUSH[3][2]-CUSH[5][2],CUSH[3][3]-CUSH[5][3])/D);
      mid.push((CUSH[1][0]-CUSH[0][2])/D,(CUSH[3][0]-CUSH[2][2])/D);
      return {cor,mid,maxv:MAXV*60/TW,par:CB8.t}})()""")
    for c in r['cor']:
        assert abs(c - 1.75) < 0.005, r
    for m in r['mid']:
        assert abs(m - 2 * 23.4 / 23.5) < 1e-6, r          # orta ağız aynı (≈2,0 çap)
    assert abs(r['maxv'] - 3.0) < 1e-9 and r['par'] == 0.9, r
    no_errors(g)


JS = r"""(o)=>{startGame('2p',null,{kind:'2p',game:'8'});turn=0;over=false;for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}
  if(!window._cbW){window._cbW=cushBounce;cushBounce=function(b,nx,ny,vn,jaw){_cbW.apply(this,arguments);if(window._L)_L.push([_fr,_sub,jaw?1:0,nx,ny]);};
    const _ps=physStep;physStep=function(){window._sub=(window._sub||0)+1;return _ps.apply(this,arguments);};}
  const L=[];window._L=L;window._fr=0;window._sub=0;cue.x=o.x;cue.y=o.y;cue.vx=Math.cos(o.a)*o.v;cue.vy=Math.sin(o.a)*o.v;cue.wx=cue.vx;cue.wy=cue.vy;cue.wz=0;moving=true;shots=1;
  for(let f=0;f<300;f++){_fr=f;if(!stepFrame())break;}window._L=null;return L;}"""


def test_cene_temasi_tek_kez(game):
    """Köşe ağzına 120 atış: aynı çene teması (aynı normal) art arda iki kez işlenmez; her çene sekmesi tek olaydır."""
    g = game(); g.login()
    rep = 0; jaw = 0
    for sx, sy in ((380, 190), (200, 300), (500, 120)):
        for k in range(-40, 41, 4):
            tx, ty = -2 + k * 0.9, -2 - k * 0.9
            a = math.atan2(ty - sy, tx - sx)
            for v in (6, 14):
                L = g.js(JS, {'x': sx, 'y': sy, 'a': a, 'v': v})
                jaw += sum(1 for e in L if e[2])
                for i in range(1, len(L)):
                    same = abs(L[i][3] - L[i - 1][3]) < .06 and abs(L[i][4] - L[i - 1][4]) < .06
                    if same and L[i][1] - L[i - 1][1] <= 40:     # 2 kare içinde aynı normalle ikinci sekme = aynı temas tekrar
                        rep += 1
    assert jaw > 40, jaw
    assert rep == 0, rep
    no_errors(g)


def test_bant_sonrasi_kisa_kayma(game):
    """surum-111 (referans video 2): sert dik çarpmada dönüş tam ters dönmez → banttan sonra kısa kayma ile ek hız kaybı; yavaş dokunuşta etki yok."""
    g = game(); g.login()
    r = g.js(r"""()=>{const D=2*R,run=v=>{startGame('2p',null,{kind:'2p',game:'8'});for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}shots=1;
        cue.x=TW*.3;cue.y=TH-R-40;cue.vx=0;cue.vy=v*D/60;cue.wx=0;cue.wy=cue.vy;moving=true;let hit=-1,slip=0;const L=[];
        for(let n=0;n<40;n++){stepFrame();L.push(Math.hypot(cue.vx,cue.vy)*60/D);if(hit<0&&cue.vy<0){hit=n;slip=Math.abs(cue.vy-cue.wy)/Math.abs(cue.vy);}}
        const s0=L[hit],s1=L[Math.min(L.length-1,hit+15)];return {slip,drop:1-s1/s0};};
      return {fast:run(50),slow:run(4)};}""")
    assert r['fast']['slip'] > 0.3 and r['fast']['drop'] > 0.03, r   # sert: kayma başlar, 0,25 sn'de yuvarlanmanın (%0,9) çok üstünde kayıp
    assert r['slow']['slip'] < 0.12, r                                # yavaş dokunuş: neredeyse yuvarlanarak döner
    no_errors(g)
