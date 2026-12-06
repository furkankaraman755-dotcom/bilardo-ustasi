"""surum-109 (referans video karşılaştırması): açılışta üçgen tamamen dağılır (küme çözücü, SADECE açılış atışında), cebe giriş referans videodaki gibi (kararıp küçülme
yok; içeride seker, kenarın altına kayar), çizgili toplarda numara dairesi küçük (renk belirgin), ıstaka vuruştan hemen sonra kaybolur."""
from conftest import no_errors

BREAK = r"""()=>{let st=0,mv=0,pt=0,n=0,back=0;const res=[];for(let k=0;k<12;k++){startGame('2p',null,{kind:'2p',game:'8'});turn=0;over=false;cueElev=0;spinX=spinY=0;
  const p0=balls.map(b=>[b.x,b.y]);const ap=balls.filter(b=>b!==cue).reduce((m,b)=>b.x<m.x?b:m);cue.y=TH/2+(k%4-1.5)*30;
  aim=aimDraw=Math.atan2(ap.y-cue.y+((k>>2)-1)*.5,ap.x-cue.x);power=k%2?100:80;shoot();let f=0,cx=null;for(;f<5000;f++){if(!stepFrame())break;if(f===20)cx=cue.vx;}
  const D=2*R;balls.forEach((b,i)=>{if(b===cue)return;const d=b.pot?99:Math.hypot(b.x-p0[i][0],b.y-p0[i][1])/D;if(d>2)mv++;if(d<0.5)st++;if(b.pot)pt++;});if(cx<0)back++;n++;
  res.push(balls.map(b=>b.pot?'P':Math.round(b.x*1e6)).join(','));}
  return {still:st/n,moved:mv/n,pot:pt/n,back,res};}"""


def test_acilis_ucgen_dagilir(game):
    g = game(); g.login()
    r = g.js(BREAK)
    assert r['still'] <= 1.0, r                    # önce ~4,9 top yerinde kalıyordu
    assert r['moved'] >= 11, r
    assert 0.3 <= r['pot'] <= 2.0, r               # referans video açılışı gibi ~1 top
    assert r['back'] >= 6, r                       # beyaz üçgenden geri seker (12 açılışın çoğunda)
    r2 = g.js(BREAK)
    assert r2['res'] == r['res']                   # aynı vuruş → birebir aynı sonuç
    no_errors(g)


def test_tekli_carpisma_degismedi(game):
    """İki topun tek başına çarpışması küme çözücüye girmez: temas hâlinde bir alt adım, çözücü açıkken ve kapalıyken birebir aynı hızlar
    (surum-110 denetçi: eski test topları temas mesafesinin dışında kuruyordu)."""
    g = game(); g.login()
    r = g.js(r"""()=>{const run=(on)=>{startGame('2p',null,{kind:'2p',game:'8'});const t=balls.find(b=>b.id===5);for(const b of balls)if(b!==cue&&b!==t){b.pot=true;b.x=b.y=-999;}
        t.x=400;t.y=190;t.vx=t.vy=t.wx=t.wy=t.wz=0;const ang=.25,d=2*R+0.01;cue.x=400-d*Math.cos(ang);cue.y=190-d*Math.sin(ang);cue.vx=3;cue.vy=0;cue.wx=3;cue.wy=0;cue.wz=0;
        const inCl=Math.hypot(t.x-cue.x,t.y-cue.y)<2*R+CL_EPS;brkOn=on;firstHit=null;const cs=on?clusterSolve():null;physStep(1/NSUB);brkOn=false;
        return {inCl,cs,v:[cue.vx,cue.vy,t.vx,t.vy].map(x=>Math.round(x*1e9))};};
      const a=run(true),b=run(false);return {inCl:a.inCl,cs:a.cs,same:JSON.stringify(a.v)===JSON.stringify(b.v),moved:b.v[2]!==0||b.v[3]!==0};}""")
    assert r['inCl'] and r['cs'] is None, r         # temas var ama iki top: küme yok
    assert r['same'], r                             # çözücü açık/kapalı birebir aynı
    no_errors(g)


def test_kume_cozucu_sadece_acilista(game):
    """Açılış atışında (shots=0) yapışık toplar birlikte gider; sonraki atışlarda küme çözücü hiç çağrılmaz (fizik eskisi gibi)."""
    g = game(); g.login()
    SET = r"""(brk)=>{startGame('2p',null,{kind:'2p',game:'8'});const a=balls.find(b=>b.id===5),b2=balls.find(b=>b.id===6);
      for(const b of balls)if(b!==cue&&b!==a&&b!==b2){b.pot=true;b.x=b.y=-999;}
      a.x=400;a.y=190;b2.x=400+2*R+.001;b2.y=190;cue.x=300;cue.y=190;aim=0;power=50;shots=brk?0:3;ballInHand=false;
      window._cn=0;if(!window._csW){window._csW=clusterSolve;clusterSolve=function(){_cn++;return _csW.apply(this,arguments);};}
      shoot();const on=brkOn;for(let f=0;f<43;f++){stepFrame();if(firstHit!==null&&!brk&&!cue.pot){cue.pot=true;cue.x=cue.y=-999;cue.vx=cue.vy=cue.wx=cue.wy=0;}} /* surum-112: yuvarlanan beyaz 2. kez itmesin */return {on,n:_cn,va:a.vx,vb:b2.vx,ok:[a,b2,cue].every(b=>isFinite(b.x))};}"""
    r = g.js(SET, True)
    assert r['on'] and r['n'] > 0 and r['ok'] and r['vb'] > 0 and r['va'] > 0.05 * r['vb'], r   # açılış: birlikte gider
    r = g.js(SET, False)
    assert not r['on'] and r['n'] == 0 and r['va'] < 0.05 * r['vb'], r                         # sonraki atış: eski (sıralı) fizik
    assert g.js("()=>{startGame('2p',null,{kind:'2p',game:'8'});return brkOn;}") is False
    no_errors(g)


def _sink_log(g, pk, tx, ty, pw):
    """surum-110 denetçi: gerçek saat/rAF yerine sahte saat — fizik stepFrame ile, cep animasyonu ve ıstaka 16 ms'lik sabit adımlarla sürülür."""
    return g.js(r"""(o)=>{startGame('2p',null,{kind:'2p',game:'8'});turn=0;ballInHand=false;over=false;show('game');resize();groups=[null,null];
      const t=balls.find(b=>b.id===3);for(const b of balls)if(b!==cue&&b!==t){b.pot=true;b.x=b.y=-999;}
      const p=POCKETS[o.pk];t.x=o.tx;t.y=o.ty;const a=Math.atan2(p.y-t.y,p.x-t.x);cue.x=t.x-Math.cos(a)*90;cue.y=t.y-Math.sin(a)*90;aim=aimDraw=a;spinX=spinY=0;cueElev=0;
      const pn=performance.now;let T=pn.call(performance);performance.now=()=>T;const L=[];let cueGone=null;
      try{power=o.pw;shoot();const ts=T;
        for(let f=0;f<600;f++){T+=16;if(moving&&!stepFrame())moving=false;drawCueLayer();if(cueGone===null&&!cueAnim)cueGone=T-ts;
          const s=sinks.find(q=>q.b.id===3);if(s||L.length){drawSinks();const s2=sinks.find(q=>q.b.id===3);L.push([T,s2?1:0,s2?s2.x:0,s2?s2.y:0,s2?s2.rv:0,tube.some(q=>q.id===3)?1:0]);if(!s2&&L.length>2)break;}}
      }finally{performance.now=pn;}
      return {log:L,cueGone,p:POCKETS[o.pk],R};}""", {'pk': pk, 'tx': tx, 'ty': ty, 'pw': pw})


def test_cebe_giris_referans_gibi(game):
    g = game(); g.login()
    for pk, tx, ty, pw, fast in ((3, 690, 330, 70, True), (5, 380, 330, 36, False)):
        r = _sink_log(g, pk, tx, ty, pw)
        L, p, R = r['log'], r['p'], r['R']
        on = [x for x in L if x[1]]
        assert on, ('cebe girmedi', pk)
        dur = on[-1][0] - on[0][0]
        if fast:
            assert dur < 300, dur                                     # hızlı top hemen kaybolur
        else:
            assert 200 < dur < 1450, dur                              # yavaş top içeride biraz kalır
            assert on[-1][4] > on[0][4], 'numara dönmeye devam etmeli'
        for x in on:
            assert ((x[2] - p['x']) ** 2 + (x[3] - p['y']) ** 2) ** .5 < p['r'] + 2 * R + 1, x   # delik çevresinde kalır
        assert L[-1][5] == 1                                          # sonunda haznede
        assert r['cueGone'] is not None and r['cueGone'] < 260, r['cueGone']   # ıstaka vuruştan hemen sonra kaybolur
    no_errors(g)


def test_cizgili_top_rengi_belirgin(game):
    g = game(); g.login()
    r = g.js(r"""()=>{const c=document.createElement('canvas');c.width=120;c.height=120;const x=c.getContext('2d');const o=ctx;ctx=x;
      x.save();x.translate(60,60);x.scale(4.5,4.5);drawBall({id:13,x:-RAIL,y:-RAIL,M:[1,0,0,0,1,0,0,0,1],rv:0,noShadow:1});x.restore();ctx=o;
      const d=x.getImageData(0,0,120,120).data;let col=0,tot=0;for(let i=0;i<d.length;i+=4){if(d[i+3]<200)continue;tot++;const mn=Math.min(d[i],d[i+1],d[i+2]),mx=Math.max(d[i],d[i+1],d[i+2]);if(mx-mn>60)col++;}
      return col/tot;}""")
    assert r > 0.40, r                                                # önce ~%25: numara dairesi bandı kapatıyordu
    no_errors(g)


def test_baslangic_istakasi_acilista_ucgen_dagilir(game):
    """surum-110 (Furkan): Başlangıç ıstakası %85 hızla tam güç açılışta üçgen tamamen dağılır: her top en az 1 çap yerinden oynar (en büyük yer değiştirme; geri dönen top da sayılır)."""
    g = game(); g.login()
    r = g.js(r"""()=>{save.cue=CUES[0].id;let near=0,n=0;
      for(let k=0;k<12;k++){startGame('2p',null,{kind:'2p',game:'8'});turn=0;over=false;cueElev=0;spinX=spinY=0;
        const p0=balls.map(b=>[b.x,b.y]);const ap=balls.filter(b=>b!==cue).reduce((m,b)=>b.x<m.x?b:m);cue.y=TH/2+((k%6)-2.5)*25;
        aim=aimDraw=Math.atan2(ap.y-cue.y+((k/6|0)-.5)*.4,ap.x-cue.x);power=100;shoot();const mx=balls.map(()=>0);for(let f=0;f<6000;f++){const r=stepFrame();balls.forEach((b,i)=>{mx[i]=b.pot?99:Math.max(mx[i],Math.hypot(b.x-p0[i][0],b.y-p0[i][1]));});if(!r)break;}
        balls.forEach((b,i)=>{if(b===cue)return;if(mx[i]<2*R)near++;});n++;}
      return {pf:cuePowF(cueRaw(0)),near:near/n};}""")
    assert abs(r['pf'] - 0.85) < 1e-9, r            # normal atışlarda %85 kalır
    assert r['near'] == 0, r                         # açılışta hiç kıpırdamayan (1 çaptan az) top kalmaz
    no_errors(g)
