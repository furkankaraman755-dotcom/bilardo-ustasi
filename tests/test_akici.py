"""surum-112: 120 Hz ekranda akıcı hareket — çizimde ara konum (AKICI112) + referans kayma (MU_S 0,145, SPIN_K 1,0).
Fizik sabit 1/60 sn adımda kalır; çizim son iki fizik durumu arasında acc/STEP oranıyla gösterilir, sonra gerçek konum geri konur."""
from conftest import no_errors

# gerçek oyun döngüsü (loop) elle sürülür: rAF zinciri durdurulur, ts 8,33 ms ± titreşimle verilir (120 Hz telefon)
RUN = r"""(on)=>{window.requestAnimationFrame=()=>0;
  startGame('2p',null,{kind:'2p',game:'8'});turn=0;ballInHand=false;over=false;cueElev=0;shots=1;
  for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}cue.x=80;cue.y=190;aim=0;spinX=spinY=0;power=40;
  window.AKICI_ON=on;const seen=[];const _db=drawBall;drawBall=function(b){if(b===cue)seen.push(b.x);return _db.apply(this,arguments);};
  let ts=100000;lastTs=ts;acc=0;shoot();strikeAt=0;let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};
  const xs=[];for(let f=0;f<90;f++){ts+=8.333+(rnd()-.5)*3;seen.length=0;loop(ts);if(seen.length)xs.push(seen[seen.length-1]);}
  drawBall=_db;window.AKICI_ON=true;
  const inc=[];for(let i=6;i<60;i++)inc.push(xs[i]-xs[i-1]);
  return {inc,real:cue.x,last:xs[xs.length-1],moving};}"""


def test_120hz_akici_cizim(game):
    g = game(); g.login()
    off = g.js(RUN, False)
    on = g.js(RUN, True)
    assert min(off['inc']) < 0.01, off['inc'][:12]                    # ara konum yokken bazı karelerde top hiç kıpırdamıyor (takılma)
    assert min(on['inc']) > 0 and max(on['inc']) / min(on['inc']) < 2.2, on['inc'][:12]  # ara konumla her karede ilerler, adımlar düzgün
    s_off, s_on = sum(off['inc']), sum(on['inc'])
    assert abs(s_off - s_on) < 0.6 * max(off['inc']) + 1, (s_off, s_on)  # toplam yol aynı (en çok 1 adım geriden)
    no_errors(g)


def test_cizim_fizigi_degistirmez(game):
    """draw() ara konumla çizer ama gerçek konumu geri koyar: çizimli ve çizimsiz atış birebir aynı biter."""
    g = game(); g.login()
    r = g.js(r"""()=>{window.requestAnimationFrame=()=>0;const one=(drawing)=>{startGame('2p',null,{kind:'2p',game:'8'});turn=0;ballInHand=false;over=false;cueElev=0;shots=1;
        cue.x=TW*.25;cue.y=TH/2+7;aim=aimDraw=0.013;spinX=.3;spinY=-.4;power=73;shoot();strikeAt=0;
        for(let f=0;f<6000;f++){const mv=stepFrame();if(drawing){acc=STEP*((f*7)%10)/10;draw();drawCueLayer();}if(!mv)break;}
        return balls.map(b=>b.pot?'P':[b.x,b.y].join(':')).join('|');};
      const a=one(false),b=one(true);
      /* ara konum hesabı: acc = STEP/4 → çizilen = önceki + (şimdiki−önceki)/4; çizimden sonra gerçek konum yerinde */
      startGame('2p',null,{kind:'2p',game:'8'});for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}cue.x=100;cue.y=190;aim=0;power=60;shoot();strikeAt=0;
      for(let f=0;f<5;f++)stepFrame();moving=true;acc=STEP/4;let got=null;const _db=drawBall;drawBall=function(b){if(b===cue)got=b.x;return _db.apply(this,arguments);};
      draw();drawBall=_db;const want=cue._px+(cue.x-cue._px)/4;
      return {same:a===b,got,want,real:cue.x,restored:cue.x!==got};}""")
    assert r['same'], r
    assert abs(r['got'] - r['want']) < 1e-9 and r['restored'], r
    no_errors(g)


def test_referans_kayma_ve_falso_sabitleri(game):
    """Referans video kıyası 3: kayma ≈22 çap/sn², ortadan vuruşta yuvarlanmaya 0,2–0,6 sn'de geçer ve ~2/7 hız kaybeder; kalkık ıstaka eski falso gücü."""
    g = game(); g.login()
    r = g.js(r"""()=>{window.requestAnimationFrame=()=>0;startGame('2p',null,{kind:'2p',game:'8'});for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}
      cue.x=60;cue.y=190;cue.vx=33*2*R/60;cue.vy=0;cue.wx=cue.wy=0;cue.wz=0;moving=true;let f=0;
      while(f<300&&Math.hypot(cue.vx-cue.wx,cue.vy-cue.wy)>.02){stepFrame();f++;}
      return {MU_S,SPIN_K,SPIN_KE,slideDec:MU_S*3600/(2*R),rollT:f/60,vr:Math.hypot(cue.vx,cue.vy)*60/(2*R),
        k0:strikeState(10,0,0,1,0,1).wx/-10,k30:strikeState(10,0,0,1,30,1).wx/-10/(1+1.2*Math.sin(30*Math.PI/180))};}""")
    assert r['MU_S'] == 0.145 and r['SPIN_K'] == 1.0 and r['SPIN_KE'] == 1.7, r
    assert 20 < r['slideDec'] < 24, r                      # referans 18–27 çap/sn²
    assert 0.2 < r['rollT'] < 0.6, r                       # referans 0,15–0,4 sn (33 çap/sn'de)
    assert abs(r['vr'] - 33 * 5 / 7) < 0.6, r              # kayıp 2/7 (referans 33 → 22)
    assert abs(r['k0'] - 1.0) < 1e-9 and abs(r['k30'] - 1.7) < 1e-9, r
    no_errors(g)
