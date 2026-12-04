"""AŞAMA 8T (8T-01, 8T-02, 8T-03): 8 Top kural testleri — endShot'un her durumu ayrı, bant faulü, masadan çıkan top."""
from conftest import no_errors

# endShot'u doğrudan sınar: atış sonucunu (ilk temas, giren toplar, bant, masadan çıkan) elle kurar.
ES = r'''(o)=>{startGame('2p',null,{kind:'2p',game:o.game||'8'});
 let res={over:null};const g0=gameOver;gameOver=function(w,m){res.over={w,m};over=true;};
 groups=o.groups||[null,null];turn=0;shots=o.brk?1:5;ballInHand=false;
 shotCtx={g:groups[0],cleared:!!o.cleared,isBreak:!!o.brk,low:o.low||1,call:o.call==null?null:o.call};
 for(const id of (o.gone||[])){const b=balls.find(x=>x.id===id);b.pot=true;}
 firstHit=o.first==null?null:o.first;shotPotted=(o.pot||[]).slice();railHit8=!!o.rail;shotOff=(o.off||[]).slice();
 for(const id of shotPotted){const b=balls.find(x=>x.id===id);b.pot=true;b.pk=o.pk==null?0:o.pk;}
 for(const id of shotOff){const b=balls.find(x=>x.id===id);b.pot=true;b.off=true;}
 try{endShot();}finally{gameOver=g0;}
 const c=balls.find(b=>b.id===0);
 const r={over:res.over,turn,bih:ballInHand,groups:groups.slice(),msg:document.getElementById('toast').textContent,
  cueOn:!c.pot,cueIn:c.x>=0&&c.x<=TW&&c.y>=0&&c.y<=TH};
 for(const id of [...(o.off||[]),8]){const b=balls.find(x=>x.id===id);r['b'+id]={pot:b.pot,off:!!b.off,x:b.x,y:b.y};}
 clearTimeout(aiTimer);return r;}'''


def es(g, **o):
    return g.js(ES, o)


def test_8t03_kural_durumlari(game):
    g = game(seed=7)
    # açılış: top girmese de bant faulü yok (8T-04 ayrı)
    r = es(g, brk=True, first=1)
    assert not r['bih'] and r['turn'] == 1 and 'Faul' not in r['msg'], r
    # açılışta 8 girerse geri konur, oyun bitmez
    r = es(g, brk=True, first=1, pot=[8], rail=True)
    assert r['over'] is None and not r['b8']['pot'], r
    # açılışta giren 8 geri konurken beyazın üstüne konmaz (denetçi)
    r = g.js("""()=>{startGame('2p',null,{kind:'2p',game:'8'});const c=balls[0],e=balls.find(b=>b.id===8);
      for(const b of balls)if(b.id&&b.id!==8)b.pot=true;c.x=TW*.72;c.y=TH/2;turn=0;shots=1;ballInHand=false;
      shotCtx={g:null,cleared:false,isBreak:true,low:1,call:null};firstHit=1;shotPotted=[8];railHit8=true;shotOff=[];e.pot=true;
      endShot();clearTimeout(aiTimer);return Math.hypot(e.x-c.x,e.y-c.y)/R}""")
    assert r > 2, r
    # açık masa: top soktu → grup seçilir, devam
    r = es(g, first=3, pot=[3])
    assert r['turn'] == 0 and r['groups'] == ['solid', 'stripe'] and not r['bih'], r
    r = es(g, first=11, pot=[11])
    assert r['turn'] == 0 and r['groups'] == ['stripe', 'solid'], r
    # açık masa: bant var, top yok → sıra geçer, faul yok
    r = es(g, first=3, rail=True)
    assert r['turn'] == 1 and not r['bih'] and 'Faul' not in r['msg'], r
    # açık masada ilk 8'e vurmak faul
    r = es(g, first=8, rail=True)
    assert r['bih'] and '8 numaraya' in r['msg'], r
    # grup belli: önce rakibin topuna vurmak faul; girdiyse bile grup değişmez
    r = es(g, groups=['solid', 'stripe'], first=11, pot=[3], rail=True)
    assert r['bih'] and r['turn'] == 1 and 'kendi grubuna' in r['msg'] and r['groups'] == ['solid', 'stripe'], r
    # ıskalama
    r = es(g, groups=['solid', 'stripe'], rail=True)
    assert r['bih'] and 'hiçbir topa değmedi' in r['msg'], r
    # beyaz cebe
    r = es(g, groups=['solid', 'stripe'], first=3, pot=[0], rail=True)
    assert r['bih'] and r['turn'] == 1 and 'beyaz top deliğe' in r['msg'] and r['cueOn'], r
    # 8'i erken sokmak kaybettirir
    r = es(g, groups=['solid', 'stripe'], first=3, pot=[3, 8], rail=True)
    assert r['over'] and r['over']['w'] == 1 and 'erken' in r['over']['m'], r
    # grup bitti, 8 faulle (beyaz da girdi) → kayıp
    r = es(g, groups=['solid', 'stripe'], cleared=True, first=8, pot=[8, 0], rail=True)
    assert r['over'] and r['over']['w'] == 1 and 'faulle' in r['over']['m'], r
    # grup bitti, 8 seçilen cebe değil → kayıp
    r = es(g, groups=['solid', 'stripe'], cleared=True, first=8, pot=[8], pk=2, call=4, rail=True)
    assert r['over'] and r['over']['w'] == 1 and 'seçilen cebe' in r['over']['m'], r
    # grup bitti, 8 kurallı → kazanır
    r = es(g, groups=['solid', 'stripe'], cleared=True, first=8, pot=[8], rail=True)
    assert r['over'] and r['over']['w'] == 0, r
    # süre aşımı: sıra geçer, top elde
    r = g.js("()=>{startGame('2p',null,{kind:'2p',game:'8'});turn=0;shots=4;timeUp();const o={turn,bih:ballInHand};clearTimeout(aiTimer);return o}")
    assert r == {'turn': 1, 'bih': True}, r
    no_errors(g)


def test_8t01_bant_faulu(game):
    g = game(seed=7)
    # temas var, hiçbir top banda değmedi, top girmedi → faul
    r = es(g, groups=['solid', 'stripe'], first=3, rail=False)
    assert r['bih'] and r['turn'] == 1 and 'banda değmedi' in r['msg'], r
    # aynı atış, bant var → faul yok
    r = es(g, groups=['solid', 'stripe'], first=3, rail=True)
    assert not r['bih'] and r['turn'] == 1, r
    # bant yok ama top girdi → faul yok, devam
    r = es(g, groups=['solid', 'stripe'], first=3, pot=[3], rail=False)
    assert not r['bih'] and r['turn'] == 0, r
    # temastan ÖNCE değen bant sayılmaz; sonra değen sayılır
    r = g.js("""()=>{startGame('2p',null,{kind:'2p',game:'8'});const c=balls[0];
      firstHit=null;railHit8=false;cush(c);const once=railHit8;firstHit=3;cush(c);const sonra=railHit8;return {once,sonra}}""")
    assert r == {'once': False, 'sonra': True}, r
    no_errors(g)


# Gerçek fizikle: yavaş vuruş → bant yok → faul; sert vuruş → bant → faul yok
PHYS = r'''(pw)=>{startGame('2p',null,{kind:'2p',game:'8'});
 for(const b of balls)if(b.id&&b.id!==3)b.pot=true;
 const c=balls[0],t=balls.find(b=>b.id===3);c.x=TW*.35;c.y=TH/2;t.x=TW*.5;t.y=TH/2;
 groups=['solid','stripe'];turn=0;shots=5;ballInHand=false;aim=0;power=pw;spinX=spinY=0;shoot();
 let n=0;while(moving&&n<20000){n++;if(!stepFrame()){moving=false;endShot();}}
 const r={bih:ballInHand,turn,rail:railHit8,msg:document.getElementById('toast').textContent,tc:t.cush,cc:c.cush};
 clearTimeout(aiTimer);return r;}'''


def test_8t01_gercek_atis(game):
    g = game(seed=7)
    r = g.js(PHYS, 28)  # temas var, bant yok (25–30 arası)
    assert not r['rail'] and r['bih'] and 'banda değmedi' in r['msg'], r
    r = g.js(PHYS, 70)
    assert r['rail'] and not r['bih'] and r['turn'] == 1, r
    no_errors(g)


def test_8t02_masadan_cikan(game):
    g = game(seed=7)
    # renkli top masadan çıktı: cebe sayılmaz, faul, ayak noktasına geri konur, grup seçilmez
    r = es(g, first=3, rail=True, off=[3])
    assert r['bih'] and r['turn'] == 1 and 'masadan çıktı' in r['msg'], r
    assert r['b3']['pot'] is False and r['b3']['off'] is False and r['groups'] == [None, None], r
    assert 0 < r['b3']['x'] < g.js('TW') and 0 < r['b3']['y'] < g.js('TH'), r
    # 8 numara masadan çıktı: oyun bitmez, 8 geri konur
    r = es(g, groups=['solid', 'stripe'], cleared=True, first=8, rail=True, off=[8])
    assert r['over'] is None and r['b8']['pot'] is False and r['bih'], r
    # beyaz masadan çıktı: faul, beyaz masada, rakipte top elde
    r = es(g, groups=['solid', 'stripe'], first=3, rail=True, off=[0])
    assert r['bih'] and r['turn'] == 1 and 'beyaz top masadan' in r['msg'] and r['cueOn'] and r['cueIn'], r

    # fizik yolu: railStep -2 → 8 Top'ta shotPotted'a girmez, potOrder değişmez, geri konan top beyazla çakışmaz
    r = g.js("""()=>{startGame('2p',null,{kind:'2p',game:'8'});const _r=railStep;let done=false;
      railStep=function(b,f){if(b.id===3&&!done){done=true;return -2;}return _r.apply(this,arguments)};
      const c=balls[0];c.x=TW*.72;c.y=TH/2;for(const b of balls)if(b.id&&b.id!==3)b.pot=true;
      const t=balls.find(b=>b.id===3);t.x=TW*.3;t.y=TH*.3;
      groups=[null,null];turn=0;shots=5;ballInHand=false;aim=Math.PI;power=3;shoot();const po=potOrder.length;
      let n=0,inShot=null;while(moving&&n<20000){n++;if(!stepFrame()){inShot=shotPotted.slice();moving=false;endShot();}}
      railStep=_r;const d=Math.hypot(t.x-c.x,t.y-c.y);
      const o={inShot,po:potOrder.length-po,pot:t.pot,d,R,bih:ballInHand};clearTimeout(aiTimer);return o}""")
    assert r['inShot'] == [] and r['po'] == 0 and r['pot'] is False and r['d'] > 2 * r['R'], r
    assert r['bih'], r
    # 9 Top'ta eski davranış aynen (bu iş 8 Top'a özel)
    r = g.js("""()=>{startGame('2p',null,{kind:'2p',game:'9'});const _r=railStep;let done=false;
      railStep=function(b,f){if(b.id===3&&!done){done=true;return -2;}return _r.apply(this,arguments)};
      turn=0;shots=5;ballInHand=false;aim=0;power=3;shoot();let n=0,inShot=null;
      while(moving&&n<20000){n++;if(!stepFrame()){inShot=shotPotted.slice();moving=false;endShot();}}
      railStep=_r;clearTimeout(aiTimer);return inShot}""")
    assert r == [3], r
    no_errors(g)
