"""8 Top kural testleri (surum-99): endShot'un her durumu ayrı. Kurallar surum-97 ile birebir aynı (Furkan: 8T-01/8T-02 iptal)."""
from conftest import no_errors

# endShot'u doğrudan sınar: atış sonucunu (ilk temas, giren toplar, bant, masadan çıkan) elle kurar.
ES = r'''(o)=>{startGame('2p',null,{kind:'2p',game:o.game||'8'});
 let res={over:null};const g0=gameOver;gameOver=function(w,m){res.over={w,m};over=true;};
 groups=o.groups||[null,null];turn=0;shots=o.brk?1:5;ballInHand=false;
 shotCtx={g:groups[0],cleared:!!o.cleared,isBreak:!!o.brk,low:o.low||1,call:o.call==null?null:o.call};
 for(const id of (o.gone||[])){const b=balls.find(x=>x.id===id);b.pot=true;}
 firstHit=o.first==null?null:o.first;shotPotted=(o.pot||[]).slice();
 for(const id of shotPotted){const b=balls.find(x=>x.id===id);b.pot=true;b.pk=o.pk==null?0:o.pk;}
 try{endShot();}finally{gameOver=g0;}
 const c=balls.find(b=>b.id===0);
 const r={over:res.over,turn,bih:ballInHand,groups:groups.slice(),msg:document.getElementById('toast').textContent,
  cueOn:!c.pot,cueIn:c.x>=0&&c.x<=TW&&c.y>=0&&c.y<=TH};
 for(const id of [8]){const b=balls.find(x=>x.id===id);r['b'+id]={pot:b.pot,x:b.x,y:b.y};}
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


def test_eski_kural_bant_ve_masadan_cikan(game):
    """surum-97 davranışı: temastan sonra bant faulü YOK; masadan çıkan top cebe girmiş sayılır (8T-01/02 iptal)."""
    g = game(seed=7)
    r = es(g, groups=['solid', 'stripe'], first=3)          # temas var, bant yok, top girmedi
    assert not r['bih'] and r['turn'] == 1 and 'Faul' not in r['msg'], r
    r = g.js("""()=>{startGame('2p',null,{kind:'2p',game:'8'});const _r=railStep;let done=false;
      railStep=function(b,f){if(b.id===3&&!done){done=true;return -2;}return _r.apply(this,arguments)};
      turn=0;shots=5;ballInHand=false;aim=0;power=3;shoot();let n=0,inShot=null;
      while(moving&&n<20000){n++;if(!stepFrame()){inShot=shotPotted.slice();moving=false;endShot();}}
      railStep=_r;clearTimeout(aiTimer);return {inShot,g:[typeof railHit8,typeof offBall]}}""")
    assert r == {'inShot': [3], 'g': ['undefined', 'undefined']}, r
    no_errors(g)


def test_cep_elle_secilir_bir_kez_degisir(game):
    """surum-99 (arkadaşın notu): 8 Top 'Tüm Toplar Cep Seç' odasında cep ıstakanın yönüne göre kendiliğinden seçilmez;
    oyuncu cebe dokunarak seçer, bir kez değiştirebilir, ikinci değişiklik olmaz; seçmeden vuramaz."""
    g = game(seed=7); g.login()
    r = g.js("""async()=>{const room=ROOMS.find(r=>r.rule==='call_all');startGame('ai','easy',{kind:'match',room,game:'8',label:'t'});
      clearTimeout(aiTimer);turn=0;shots=3;ballInHand=false;over=false;moving=false;groups=[null,null];aim=0;
      await new Promise(r=>setTimeout(r,400));const auto=callPk;
      const tap=k=>{const q=POCKETS[k],rc=cv.getBoundingClientRect();cv.dispatchEvent(new PointerEvent('pointerdown',{clientX:rc.left+(q.x+RAIL)*scale,clientY:rc.top+(q.y+RAIL)*scale,pointerId:7,bubbles:true}));
        cv.dispatchEvent(new PointerEvent('pointerup',{clientX:rc.left+(q.x+RAIL)*scale,clientY:rc.top+(q.y+RAIL)*scale,pointerId:7,bubbles:true}));
        return {pk:callPk,ch:callChg,msg:document.getElementById('toast').textContent};};
      power=40;shoot();const blocked={moving,msg:document.getElementById('toast').textContent};
      const a=tap(2),b=tap(4),c=tap(0),d=tap(4);
      power=40;shoot();const after={moving,pk:callPk,ch:callChg,call:shotCtx.call};moving=false;clearTimeout(aiTimer);
      return {cr:callRule(),auto,blocked,a,b,c,d,after}}""")
    assert r['cr'] and r['auto'] is None, r                                       # nişan cebi kendisi seçmiyor
    assert not r['blocked']['moving'] and 'cebi seç' in r['blocked']['msg'], r     # cep seçmeden vurulmaz
    assert r['a']['pk'] == 2 and r['a']['ch'] == 0 and 'Cep seçildi' in r['a']['msg'], r
    assert r['b']['pk'] == 4 and r['b']['ch'] == 1, r                              # bir kez değişti
    assert r['c']['pk'] == 4 and 'bir kez' in r['c']['msg'], r                     # ikinci değişiklik yok
    assert r['d']['pk'] == 4, r
    assert r['after']['moving'] and r['after']['call'] == 4 and r['after']['pk'] is None and r['after']['ch'] == 0, r
    no_errors(g)


def test_rakibin_cebi_ezilmez(game):
    """surum-100 (Not 4): 'Tüm Toplar Cep Seç' odasında yapay zekânın seçtiği cep nişan çizimiyle değişmez;
    cep seçemediyse sol üst cebe (0) değil, topun gideceği yöne en uygun cebe düşer."""
    g = game(seed=7); g.login()
    r = g.js("""async()=>{const room=ROOMS.find(r=>r.rule==='call_all');startGame('ai','easy',{kind:'match',room,game:'8',label:'t'});
      clearTimeout(aiTimer);for(const b of balls)if(b.id&&b.id!==3){b.pot=true;b.x=-999;}
      const q=POCKETS.reduce((a,p)=>p.x+p.y>a.x+a.y?p:a),kq=POCKETS.indexOf(q),t=balls.find(b=>b.id===3);
      t.x=q.x-120;t.y=q.y-60;const d=Math.hypot(q.x-t.x,q.y-t.y),ux=(q.x-t.x)/d,uy=(q.y-t.y)/d;cue.x=t.x-ux*200;cue.y=t.y-uy*200;
      turn=1;shots=3;ballInHand=false;over=false;moving=false;groups=[null,null];aim=aimDraw=Math.atan2(uy,ux);aiShowAim=true;
      callPk=kq===2?1:2;const keep=callPk;await new Promise(r=>setTimeout(r,400));const after=callPk;   /* nişan çizimi yapay zekânın cebini ezmez */
      callPk=null;power=40;shoot();const call=shotCtx.call;moving=false;clearTimeout(aiTimer);
      return {keep,after,call,kq,pk:aiPk(Math.atan2(uy,ux))}}""")
    assert r['after'] == r['keep'], r
    assert r['call'] == r['kq'] and r['kq'] != 0 and r['pk'] == r['kq'], r
    no_errors(g)
