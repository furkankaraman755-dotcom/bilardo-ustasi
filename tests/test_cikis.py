"""surum-105: Ayarlar → Hesap → Çıkış Yap (gerçek dokunuş, iki dokunuşla onay) → giriş ekranı; yeniden açılışta da giriş;
tekrar girişte menü ve ilerleme korunur."""
from conftest import no_errors


def tap(g, sel):
    b = g.page.locator(sel).bounding_box()
    assert b and b['width'] > 10 and b['height'] > 10, (sel, b)
    g.page.touchscreen.tap(b['x'] + b['width'] / 2, b['y'] + b['height'] / 2); g.wait(250)


def scr(g):
    return g.js("(document.querySelector('.screen.show')||{}).id")


def test_cikis_yap(game):
    g = game(); g.login()
    g.js("save.coins=777777;persist();show('menu')"); g.wait(300)
    g.js("openSettings()"); g.wait(300)
    tap(g, ".st4M button[data-t='hes']")
    assert g.js("!!document.getElementById('stOut')")
    vis = g.js("(()=>{const b=document.getElementById('stOut').getBoundingClientRect(),c=document.getElementById('stC').getBoundingClientRect();return b.bottom<=innerHeight&&b.right<=innerWidth&&b.top>=0;})()")
    if not vis:  # küçük ekranda kaydırılarak görünür
        g.js("document.getElementById('stOut').scrollIntoView({block:'center'})"); g.wait(200)
    tap(g, "#stOut")                                   # 1. dokunuş: onay ister
    assert scr(g) == 'menu' and g.js("document.getElementById('stOut').classList.contains('arm')")
    tap(g, "#stOut")                                   # 2. dokunuş: çıkış
    g.wait(400)
    assert scr(g) == 'login', scr(g)
    assert g.js("localStorage.getItem('bba_out')") == '1'
    assert g.js("document.getElementById('dlg').style.display") != 'flex'
    assert g.js("!!document.querySelector('#login .l8')")      # yeni giriş ekranı (LOGIN8) kurulu
    g.js("persist()"); g.reload(); g.wait(3500)                # yeniden açılış: yine giriş ekranı
    assert scr(g) == 'login', scr(g)
    g.js("LOGIN8.open('misafir')"); g.wait(200)
    g.js("save.country=save.country||'TR';show('menu')"); g.wait(300)   # girişten sonra menü → bayrak silinir
    assert scr(g) == 'menu'
    assert g.js("localStorage.getItem('bba_out')") is None
    assert g.js("save.coins") == 777777                        # ilerleme silinmedi
    g.reload(); g.wait(3500)
    assert scr(g) == 'menu', scr(g)
    no_errors(g)


def test_onay_suresi_dolar(game):
    g = game(); g.login(); g.js("show('menu');openSettings();stTab='hes';stRender()"); g.wait(200)
    g.js("document.getElementById('stOut').click()")
    assert g.js("document.getElementById('stOut').classList.contains('arm')")
    g.wait(3300)
    assert not g.js("document.getElementById('stOut').classList.contains('arm')")
    assert scr(g) == 'menu'
    no_errors(g)
