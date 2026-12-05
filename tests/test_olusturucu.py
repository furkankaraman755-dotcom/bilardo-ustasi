"""surum-95: Antrenman → Oluşturucu Modu (serbest masa düzenleyici)."""
from conftest import no_errors


def gir(g):
    g.login(); g.js("show('menu')"); g.wait(300)
    g.js("document.getElementById('mSolo').click()"); g.wait(300)
    assert g.js("document.getElementById('antr').classList.contains('on')")
    g.js("document.getElementById('aOlus').click()"); g.wait(700)
    assert g.js("[document.querySelector('.screen.show').id,BLD.on(),$('game').classList.contains('bld')]") == ['game', True, True]


def xy(g, bid):
    return g.js(f"(()=>{{const b=balls.find(q=>q.id==={bid}),r=cv.getBoundingClientRect();return [r.left+(b.x+RAIL)*scale,r.top+(b.y+RAIL)*scale]}})()")


def bekle(g):
    g.page.wait_for_function("!moving", timeout=20000); g.wait(300)


def test_menu_ve_panel(game):
    g = game(); gir(g)
    # çevrim dışı egzersiz: süre yok, rakip yok, el top yok
    assert g.js("[timerOn(),mode,ballInHand,G()]") == [False, 'solo', False, 'practice']
    # panel masanın üstünde, falso topuyla çakışmıyor
    r = g.js("(()=>{const p=$('bldP').getBoundingClientRect(),s=$('spin').getBoundingClientRect(),t=cv.getBoundingClientRect();return [p.right<=s.left,p.bottom<=t.top+1,p.width>300]})()")
    assert r == [True, True, True]
    # palet: masadaki toplar soluk, 1-8 / 8-15
    assert g.js("[...document.querySelectorAll('#bldP .bdb')].map(e=>+e.dataset.id)") == [1, 2, 3, 4, 5, 6, 7, 8]
    assert g.js("document.querySelectorAll('#bldP .bdb.on').length") == 8
    g.js("document.querySelector('#bldP .bt').click()"); g.wait(100)
    assert g.js("[...document.querySelectorAll('#bldP .bdb')].map(e=>+e.dataset.id)") == [8, 9, 10, 11, 12, 13, 14, 15]
    # Serbest Egzersiz yolu eskisi gibi
    g.js("show('menu')"); g.js("document.getElementById('mSolo').click()"); g.wait(200)
    g.js("document.getElementById('aSerb').click()"); g.wait(500)
    assert g.js("[BLD.on(),$('game').classList.contains('bld'),ballInHand,G()]") == [False, False, True, 'practice']
    no_errors(g)


def test_diz_temizle_ekle_surukle(game):
    g = game(); gir(g)
    g.js("document.querySelector('#bldP .bc').click()"); g.wait(100)
    assert g.js("balls.filter(b=>!b.pot).map(b=>b.id)") == [0]
    assert g.js("document.querySelectorAll('#bldP .bdb.on').length") == 0
    g.js("document.querySelector('#bldP .bk9').click()"); g.wait(100)
    assert sorted(g.js("balls.filter(b=>!b.pot&&b.id).map(b=>b.id)")) == list(range(1, 10))
    g.js("document.querySelector('#bldP .bk3').click()"); g.wait(100)
    assert len(g.js("balls.filter(b=>!b.pot&&b.id)")) == 15
    # dizilimde çakışma yok, hepsi geçerli yerde
    assert g.js("balls.filter(b=>!b.pot).every(b=>BLD.okAt(b.x,b.y,b,-.01))")
    g.js("BLD.clear()")
    # paletten dokunma: boş yere eklenir
    g.js("document.querySelector('#bldP .bt').click()") if g.js("+document.querySelector('#bldP .bdb').dataset.id") != 1 else None
    b3 = g.page.locator("#bldP .bdb[data-id='3']").bounding_box()
    g.page.mouse.click(b3['x'] + b3['width'] / 2, b3['y'] + b3['height'] / 2); g.wait(150)
    assert g.js("(()=>{const b=balls.find(q=>q.id===3);return !b.pot&&BLD.okAt(b.x,b.y,b,0)})()")
    assert g.js("document.querySelector(\"#bldP .bdb[data-id='3']\").classList.contains('on')")
    # paletten sürükle: bırakılan yere (cebe yakın bırakınca en yakın geçerli yere) oturur
    b5 = g.page.locator("#bldP .bdb[data-id='5']").bounding_box()
    tgt = g.js("(()=>{const r=cv.getBoundingClientRect();return [r.left+(RAIL+TW*.5)*scale,r.top+(RAIL+TH*.3)*scale]})()")
    m = g.page.mouse; m.move(b5['x'] + 15, b5['y'] + 15); m.down(); m.move(tgt[0], tgt[1], steps=10); g.wait(80)
    m.up(); g.wait(150)
    p = g.js("(()=>{const b=balls.find(q=>q.id===5);return [b.pot,b.x,b.y]})()")
    assert not p[0] and abs(p[1] - 380) < 4 and abs(p[2] - 114) < 4
    # köşe cebine bırakılan top cebin dışına oturur
    m.move(*xy(g, 5)); m.down()
    corner = g.js("(()=>{const r=cv.getBoundingClientRect();return [r.left+(RAIL+2)*scale,r.top+(RAIL+2)*scale]})()")
    m.move(corner[0], corner[1], steps=10); g.wait(60); m.up(); g.wait(150)
    assert g.js("(()=>{const b=balls.find(q=>q.id===5);return !b.pot&&BLD.okAt(b.x,b.y,b,0)&&POCKETS.every(p=>Math.hypot(p.x-b.x,p.y-b.y)>p.r+5)})()")
    # top üstüne bırakılınca üst üste binmez; beyaz top da sürüklenir
    m.move(*xy(g, 0)); m.down(); m.move(*xy(g, 3), steps=10); g.wait(60); m.up(); g.wait(150)
    assert g.js("Math.hypot(cue.x-balls.find(q=>q.id===3).x,cue.y-balls.find(q=>q.id===3).y)>=2*R")
    # palet dışına sürükleyip masaya bırakılmazsa top palette kalır
    b7 = g.page.locator("#bldP .bdb[data-id='7']").bounding_box()
    m.move(b7['x'] + 15, b7['y'] + 15); m.down(); m.move(b7['x'] + 60, b7['y'] + 8, steps=6); m.up(); g.wait(100)
    assert g.js("balls.find(q=>q.id===7).pot")
    no_errors(g)


def test_atis_palete_doner_ve_geri_yukle(game):
    g = game(); gir(g)
    g.js("BLD.clear()")
    # 1 numara köşe cebinin önünde, beyaz düz arkasında
    g.js("""(()=>{const b=balls.find(q=>q.id===1);b.pot=false;b.x=TW-60;b.y=TH-60;b.vx=b.vy=0;cue.x=TW-200;cue.y=TH-200;
      aim=Math.atan2(b.y-cue.y,b.x-cue.x);spinX=spinY=0;power=55;strikeAt=0;shoot();})()""")
    assert g.js("BLD.state().snap.length") == 16
    bekle(g)
    assert g.js("balls.find(q=>q.id===1).pot")
    assert g.js("[over,BLD.on(),document.querySelector(\"#bldP .bdb[data-id='1']\").classList.contains('on')]") == [False, True, False]
    assert not g.js("document.querySelector('#bldP .br').disabled")
    g.js("spinX=.4;spinY=-.3")
    g.js("document.querySelector('#bldP .br').click()"); g.wait(100)
    assert g.js("[spinX,spinY]") == [0, 0]  # atıştaki falso geri gelir (atışta 0'dı)
    assert g.js("(()=>{const b=balls.find(q=>q.id===1);return [b.pot,Math.round(b.x),Math.round(b.y),Math.round(cue.x),Math.round(cue.y)]})()") == [False, 700, 320, 560, 180]
    # beyaz top cebe girerse son durduğu yere döner
    g.js("BLD.clear()")
    g.js("cue.x=TW-120;cue.y=TH-120;aim=Math.atan2(TH+12-cue.y,TW+12-cue.x);power=45;strikeAt=0;shoot()")
    bekle(g)
    assert g.js("[cue.pot,Math.round(cue.x),Math.round(cue.y),over]") == [False, 640, 260, False]
    # tüm toplar girse bile yeni oyun başlamaz (masa kullanıcınındır)
    g.wait(1200)
    assert g.js("balls.filter(b=>!b.pot).length") == 1
    no_errors(g)


def test_cikis_ve_diger_modlar(game):
    g = game(); gir(g)
    g.js("document.querySelector('#bldP .bx').click()"); g.wait(300)
    assert g.js("document.querySelector('.screen.show').id") == 'game'  # tek dokunuş: onay ister
    g.js("document.querySelector('#bldP .bx').click()"); g.wait(300)
    assert g.js("document.querySelector('.screen.show').id") == 'menu'
    g.js("startGame('2p')"); g.wait(400)
    assert g.js("[BLD.on(),$('game').classList.contains('bld'),getComputedStyle($('bldP')).display,ballInHand]") == [False, False, 'none', True]
    # normal modda topa dokunmak topu sürüklemez (yalnızca nişan)
    before = g.js("balls.find(q=>q.id===1).x")
    m = g.page.mouse; p = xy(g, 1); m.move(*p); m.down(); m.move(p[0] - 50, p[1] - 30, steps=6); m.up(); g.wait(100)
    assert g.js("balls.find(q=>q.id===1).x") == before
    no_errors(g)


def test_geri_yukle_ayni_fizik_ve_diz_acilis(game):
    """surum-110 denetçi: "Dizilimi geri yükle" atışın açılış olup olmadığını (shots) da geri getirir → aynı atış aynı fizikle;
    "Üçgen diz" yeni açılış sayılır (küme çözücü + açılış gücü)."""
    g = game(); gir(g)
    g.js("BLD.rack(15)")
    assert g.js("shots") == 0
    r = g.js("""(()=>{const one=balls.filter(b=>b.id&&!b.pot).reduce((m,b)=>b.x<m.x?b:m);cue.x=TW*0.25;cue.y=TH/2;aim=Math.atan2(one.y-cue.y,one.x-cue.x);power=90;strikeAt=0;
      shoot();const on=brkOn;for(let f=0;f<6000;f++){if(!stepFrame())break;}moving=false;try{endShot();}catch(_){}
      const a=balls.map(b=>b.pot?'P':Math.round(b.x*1e3)).join();BLD.restore();const sh=shots;power=90;strikeAt=0;shoot();const on2=brkOn;
      for(let f=0;f<6000;f++){if(!stepFrame())break;}moving=false;return {on,on2,sh,same:a===balls.map(b=>b.pot?'P':Math.round(b.x*1e3)).join()};})()""")
    assert r['on'] and r['on2'] and r['sh'] == 0 and r['same'], r
    no_errors(g)
