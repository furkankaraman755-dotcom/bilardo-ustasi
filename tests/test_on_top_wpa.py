"""surum-110 (Furkan): 10 Top tam WPA — cep elle seçilir, açılış kuralı (1 top girer ya da 4 top banda), itme atışı (push-out),
üst üste 3 faul = kayıp (2. faulde uyarı, kurala uygun atışta sıfırlanır), masadan çıkan top faul (10 geri konur, diğerleri konmaz)."""
from conftest import no_errors
from test_on_top import START, setup, shot

ST = "(()=>TEN10.state())()"


def test_cep_elle_secilir(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW*0.5', 'TH/2'], 10: ['TW*0.8', 'TH*0.2']}, shots=2)
    r = g.js("""(()=>{cue.x=TW*0.3;cue.y=TH/2;callPk=null;callManual=false;aim=aimDraw=0;_aimC=null;drawAim();const pk=callPk;power=60;shoot();
      return {pk,moving,msg:document.getElementById('toast').textContent}})()""")
    assert r['pk'] is None and r['moving'] is False and 'cebi seç' in r['msg'], r   # cep seçilmeden vuruş yok
    no_errors(g)


def test_kural_disi_acilis_faul(game):
    g = game(); g.js(START)
    g.js("clearTimeout(aiTimer);aiBusy=false;turn=0;ballInHand=false;cue.x=TW*0.25;cue.y=TH/2")
    r = shot(g, "Math.atan2(balls.find(b=>b.id===1).y-cue.y,balls.find(b=>b.id===1).x-cue.x)", 40)
    assert 'kural dışı açılış' in r['msg'] and r['turn'] == 1 and r['ballInHand'], r
    assert g.js(ST)['fouls'] == [1, 0]
    no_errors(g)


def test_gecerli_acilis_tam_guc(game):
    """Tam güçte açılış: top girer ya da en az 4 top banda değer → faul yok (Başlangıç ıstakası, %92 açılış)."""
    g = game()
    for k in range(4):
        g.js(START)
        g.js(f"clearTimeout(aiTimer);aiBusy=false;turn=0;ballInHand=false;cue.x=TW*0.25;cue.y=TH/2+{(k - 1.5) * 30}")
        r = shot(g, "Math.atan2(balls.find(b=>b.id===1).y-cue.y,balls.find(b=>b.id===1).x-cue.x)", 100)
        assert 'kural dışı açılış' not in r['msg'], (k, r)
    no_errors(g)


def test_itme_atisi(game):
    g = game(); g.js(START)
    # 1 numaraya vurmadan, banda değmeden yumuşak itme: faul değil, rakip (yapay zekâ) oynar ya da geri verir
    setup(g, {1: ['TW*0.8', 'TH*0.2'], 2: ['TW*0.5', 'TH*0.8'], 10: ['TW*0.7', 'TH*0.7']}, shots=1)
    g.js("cue.x=TW*0.3;cue.y=TH/2;TEN10.pushUi()")
    assert g.js("document.getElementById('t10PushBox').style.display") == 'block'
    g.js("document.getElementById('t10Push').click()")
    assert g.js(ST)['pushDecl'] is True
    r = shot(g, "Math.PI", 12)           # cep seçmeden (itmede gerekmez)
    assert 'Faul' not in r['msg'] and 'tme atışı yaptın' in r['msg'], r
    s = g.js(ST)
    assert s['fouls'] == [0, 0] and s['pushDecl'] is False, s
    no_errors(g)


def test_itmede_giren_top_sayilmaz_10_geri(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW*0.5', 'TH*0.2'], 10: ['TW-40', 'TH-40'], 3: ['TW*0.3', 'TH*0.8']}, shots=1)
    g.js("cue.x=TW-40-60/Math.SQRT2;cue.y=TH-40-60/Math.SQRT2;TEN10.setPush(true)")
    r = shot(g, "Math.PI/4", 40)
    assert not r['over'] and r['ten'][0] is False and 'Faul' not in r['msg'], r   # 10 kazandırmaz, geri kondu
    assert 'geri kondu' in r['msg'], r
    no_errors(g)


def test_itme_sadece_acilistan_sonraki_atista(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW*0.5', 'TH/2'], 10: ['TW*0.8', 'TH*0.2']}, shots=2)
    g.js("TEN10.pushUi()")
    assert g.js("document.getElementById('t10PushBox').style.display") == 'none'
    setup(g, {1: ['TW*0.5', 'TH/2'], 10: ['TW*0.8', 'TH*0.2']}, shots=0)
    g.js("TEN10.pushUi()")
    assert g.js("document.getElementById('t10PushBox').style.display") == 'none'
    no_errors(g)


FOUL = "Math.PI"   # 1 numara sağda, beyaz sola yumuşak → hiçbir topa değmez


def _foul(g):
    setup(g, {1: ['TW*0.8', 'TH/2'], 10: ['TW*0.8', 'TH*0.2']}, shots=3)
    g.js("cue.pot=false;cue.x=TW*0.4;cue.y=TH/2")
    return shot(g, FOUL, 10, pocket_js="[TW,0]")


def test_uc_faul_kaybettirir(game):
    g = game(); g.js(START)
    r1 = _foul(g)
    assert 'Faul' in r1['msg'] and g.js(ST)['fouls'] == [1, 0], r1
    r2 = _foul(g)
    assert 'Dikkat! 1 faul daha yaparsan eli kaybedersin.' in r2['msg'], r2
    r3 = _foul(g)
    assert r3['over'] is True, r3
    assert '3 faul' in g.js("document.body.innerText"), 'kayıp nedeni ekranda'
    no_errors(g)


def test_faul_sayaci_kurala_uygun_atista_sifirlanir(game):
    g = game(); g.js(START)
    _foul(g); _foul(g)
    assert g.js(ST)['fouls'] == [2, 0]
    setup(g, {1: ['TW*0.5', 'TH/2'], 10: ['TW*0.8', 'TH*0.2']}, shots=3)
    g.js("cue.x=TW*0.3;cue.y=TH/2")
    r = shot(g, "0", 70, pocket_js="[TW,TH/2]")      # 1 numaraya düz, banda gider: kurala uygun
    assert 'Faul' not in r['msg'], r
    assert g.js(ST)['fouls'][0] == 0
    no_errors(g)


def test_masadan_cikan_top_faul(game):
    g = game(); g.js(START)
    setup(g, {1: ['TW*0.5', 'TH/2'], 3: ['TW*0.5', 'TH*0.2'], 10: ['TW*0.8', 'TH*0.8']}, shots=3)
    g.js("cue.x=TW*0.3;cue.y=TH/2;callPk=0;callManual=true;aim=0;power=60;shoot();"
         "for(const id of [3,10]){const b=balls.find(b=>b.id===id);b.off=shots;pot(b);}")
    g.page.wait_for_function("!moving", timeout=20000); g.wait(80)
    r = g.js("({msg:document.getElementById('toast').textContent,b3:balls.find(b=>b.id===3).pot,b10:balls.find(b=>b.id===10).pot,turn,ballInHand,over})")
    assert 'masadan çıktı' in r['msg'] and r['turn'] == 1 and r['ballInHand'] and not r['over'], r
    assert r['b3'] is True and r['b10'] is False, r                          # 3 geri konmaz, 10 geri konur
    no_errors(g)


def test_sure_dolmasi_faul_sayilir(game):
    """denetçi (WPA): süre dolması faul sayılır; 2 faulden sonra süre dolarsa el kaybedilir."""
    g = game(); g.js(START)
    _foul(g); _foul(g)
    g.js("clearTimeout(aiTimer);aiBusy=false;turn=0;over=false;timeUp()")
    assert g.js("over") is True
    no_errors(g)
