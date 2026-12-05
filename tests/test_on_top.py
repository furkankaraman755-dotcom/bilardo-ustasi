"""10 Top (WPA 10-Ball) kuralları — gerçek fizikle atış senaryoları."""
from conftest import no_errors

START = "save.name='Test';save.pid=7;persist();startGame('ai','mid',{kind:'match',room:TEN10_ROOM,game:'10',label:'10 Top'});clearTimeout(aiTimer);aiBusy=false"

def setup(g, place, shots=1, ballInHandV='false'):
    """place: {id:[x,y]} — 'TW','TH' ifadeleri kullanılabilir; listede olmayan toplar cebe girmiş sayılır."""
    js = ";".join(f"(b=>{{b.pot=false;b.x={x};b.y={y};b.vx=b.vy=0;b.wx=b.wy=b.wz=0}})(balls.find(b=>b.id==={i}))" for i, (x, y) in place.items())
    g.js(f"""clearTimeout(aiTimer);aiBusy=false;turn=0;shots={shots};ballInHand={ballInHandV};over=false;moving=false;
      balls.forEach(b=>{{if(b.id){{b.pot=true;b.x=-500;b.y=-500;}}}});{js};potOrder=[];updateHud();""")

def shot(g, aim_js, power, pocket_js=None, ball=None):
    if pocket_js:
        g.js(f"callPk=(()=>{{const [x,y]={pocket_js};let k=0,bd=1e9;POCKETS.forEach((q,i)=>{{const d=Math.hypot(q.x-x,q.y-y);if(d<bd){{bd=d;k=i;}}}});return k}})();callManual=true")
    g.js(f"aim={aim_js};power={power};shoot()")
    g.wait(300)
    g.page.wait_for_function("!moving", timeout=20000)
    g.wait(50)
    return g.js("({turn,ballInHand,over,msg:document.getElementById('toast').textContent,pot:balls.filter(b=>b.id&&b.pot).map(b=>b.id),ten:(b=>[b.pot,Math.round(b.x),Math.round(b.y)])(balls.find(b=>b.id===10))})")

def test_dizilim_1_uc_10_orta(game):
    g = game()
    g.js(START)
    r = g.js("""(()=>{const b=id=>balls.find(x=>x.id===id),rowH=Math.sqrt(3)*(R+.0005);
      return {n:balls.length,ids:balls.map(b=>b.id).sort((a,c)=>a-c),one:[b(1).x-TW*0.72,b(1).y-TH/2],ten:[b(10).x-(TW*0.72+2*rowH),b(10).y-TH/2],
        cr:callRule(),lt:legalTargets(0).map(b=>b.id)}})()""")
    assert r['n'] == 11 and r['ids'] == list(range(0, 11))
    assert abs(r['one'][0]) < .01 and abs(r['one'][1]) < .01, 'açılışta 1 numara üçgenin ucunda'
    assert abs(r['ten'][0]) < .01 and abs(r['ten'][1]) < .01, '10 numara 3. sıranın ortasında'
    assert r['cr'] is True and r['lt'] == [1]
    no_errors(g)

def test_ilk_temas_en_kucuk_degilse_faul(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW*0.85', 'TH*0.15'], 2: ['TW*0.55', 'TH/2'], 10: ['TW*0.8', 'TH*0.85']})
    g.js("cue.x=TW*0.25;cue.y=TH/2")
    r = shot(g, '0', 35, '[TW,TH/2]')
    assert r['turn'] == 1 and r['ballInHand'] is True and 'önce 1' in r['msg'], r
    no_errors(g)

def test_secilen_top_secilen_cebe_girerse_devam(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW-60', 'TH-60'], 10: ['TW*0.3', 'TH*0.2']})
    g.js("cue.x=TW-230;cue.y=TH-230")
    r = shot(g, 'Math.atan2(TH-60-cue.y,TW-60-cue.x)', 38, '[TW,TH]')
    assert 1 in r['pot'] and r['turn'] == 0 and not r['ballInHand'] and not r['over'], r
    no_errors(g)

def test_yanlis_cep_sans_eseri_girerse_rakip_secer(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW-60', 'TH-60'], 10: ['TW*0.3', 'TH*0.2']})
    g.js("cue.x=TW-230;cue.y=TH-230")
    r = shot(g, 'Math.atan2(TH-60-cue.y,TW-60-cue.x)', 38, '[0,0]')
    assert 1 in r['pot'] and 'şans eseri' in r['msg'] and not r['over'], r
    no_errors(g)

def test_10_secilen_cebe_kazandirir_odul_verilir(game):
    g = game(); g.js(START)
    c0 = g.js("save.coins")
    setup(g, {10: ['TW-60', 'TH-60']})
    g.js("cue.x=TW-230;cue.y=TH-230")
    r = shot(g, 'Math.atan2(TH-60-cue.y,TW-60-cue.x)', 38, '[TW,TH]')
    assert r['over'] is True, r
    assert g.js("save.coins") >= c0 + 5000  # ödül (+ varsa seviye ödülü)
    no_errors(g)

def test_10_yanlis_cebe_girerse_geri_konur(game):
    g = game(); g.js(START)
    setup(g, {10: ['TW-60', 'TH-60']})
    g.js("cue.x=TW-230;cue.y=TH-230")
    r = shot(g, 'Math.atan2(TH-60-cue.y,TW-60-cue.x)', 38, '[0,0]')
    assert r['over'] is False and r['ten'][0] is False and 'geri kondu' in r['msg'], r
    assert abs(r['ten'][1] - g.js("Math.round(TW*0.72)")) < 40
    no_errors(g)

def test_temastan_sonra_bant_yoksa_faul(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW*0.5', 'TH/2'], 10: ['TW*0.85', 'TH*0.2']})
    g.js("cue.x=TW*0.5-50;cue.y=TH/2;cueById(save.cue).guc=10")  # surum-101: hız V_BASE (Güç 10) — Başlangıç ×0.85 ile %15 temasa yetmez
    r = shot(g, "0", 15, "[TW,TH/2]")  # surum-92: güç eğrisi 2.2 → %12 temasa yetmiyor, %15 eski %12 hızında
    assert r['turn'] == 1 and r['ballInHand'] is True and 'banda' in r['msg'], r
    no_errors(g)

def test_rakip_devam_ya_da_pas_secimi(game):
    g = game(); g.js(START)
    g.js("TEN10.offerOption(0,'Deneme. ')"); g.wait(100)
    assert g.js("document.getElementById('dlg').style.display") == 'flex'
    g.js("document.getElementById('t10Pass').click()"); g.wait(100)
    assert g.js("turn") == 1
    g.js("clearTimeout(aiTimer);aiBusy=false;TEN10.offerOption(0,'')"); g.wait(100)
    g.js("document.getElementById('t10Go').click()"); g.wait(50)
    assert g.js("turn") == 0
    no_errors(g)

def test_ana_menu_10_top_karti_mac_acar(game):
    g = game(); g.js("save.name='Test';save.pid=7;save.coins=1e6;persist();show('menu')"); g.wait(300)
    g.js("[...document.querySelectorAll('#menu .m7 button,#menu .m7 [aria-label]')].find(b=>b.getAttribute('aria-label')==='10 Top').click()")
    g.wait(400)
    assert g.js("save.coins") == 1e6 - 2500
    g.page.wait_for_function("document.querySelector('.screen.show').id==='game'", timeout=15000)
    assert g.js("G()") == '10'
    no_errors(g)

def test_topa_dokunarak_secmek_nisani_bozmaz(game):
    g = game(w=915, h=412); g.js(START)
    setup(g, {1: ['TW*0.6', 'TH*0.3'], 3: ['TW*0.6', 'TH*0.7'], 10: ['TW*0.85', 'TH*0.5']})
    g.js("cue.x=TW*0.25;cue.y=TH/2;aim=0.123;callBall=null")
    xy = g.js("(()=>{const r=cv.getBoundingClientRect(),b=balls.find(x=>x.id===3);return [r.left+(b.x+RAIL)*scale,r.top+(b.y+RAIL)*scale]})()")
    g.page.touchscreen.tap(xy[0], xy[1]); g.wait(150)
    st = g.js("[aim,TEN10.state().callBall&&TEN10.state().callBall.id,TEN10.state().callBallManual]")
    assert abs(st[0] - 0.123) < 1e-6 and st[1] == 3 and st[2] is True, st
    g.page.touchscreen.tap(xy[0], xy[1]); g.wait(150)
    assert g.js("TEN10.state().callBallManual") is False, 'ikinci dokunuş seçimi kaldırır'
    no_errors(g)
