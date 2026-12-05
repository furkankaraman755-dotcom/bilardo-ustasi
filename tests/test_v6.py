"""surum-76: Furkan'ın görselleriyle yeni giriş, pencereler, dil, ana menü, mağaza ve masalar."""
from conftest import no_errors

def ui(g, sel):  # görünür bir düğmeye aria-label ile tıkla
    g.js(f"""(()=>{{const b=[...document.querySelectorAll('.v6h')].filter(x=>x.getAttribute('aria-label')=={sel!r}&&x.offsetParent);if(!b.length)throw new Error('yok: '+{sel!r});b[b.length-1].click();}})()""")
    g.wait(150)

TR = "localStorage.setItem('bba_lang','tr')"

def l8(g, sel):  # yeni giriş katmanında görünür bir düğmeye aria-label ile tıkla
    g.js(f"""(()=>{{const b=[...document.querySelectorAll('#login .l8h')].filter(x=>x.getAttribute('aria-label')=={sel!r}&&x.offsetParent);if(!b.length)throw new Error('yok: '+{sel!r});b[b.length-1].click();}})()""")
    g.wait(200)

def toast(g):
    return g.js("(document.querySelector('#login .l8tst')||{}).textContent||''")

def test_uye_ol_dogrula_ve_giris(game):
    """LOGIN8: Üye Ol → (test APK'da) e-posta doğrulama → Hesap Oluşturuldu → yükleme → menü; sonra Giriş Yap."""
    g = game(init=TR)
    g.js("localStorage.removeItem('bba_acc');save.pid=0;save.name='';persist();show('login')"); g.wait(300)
    l8(g, 'ÜYE OL')
    g.js("l8ad.value='Ali';l8em.value='ali@ornek.com';l8pw.value='123456'")
    l8(g, 'KAYIT OL')
    assert 'Koşul' in toast(g)
    l8(g, 'Seç'); l8(g, 'KAYIT OL'); g.wait(500)
    assert g.js("LOGIN8.state().cur") == 'dogrula'
    g.js("l8kod.value='000000'"); l8(g, 'DOĞRULA'); assert 'hatalı' in toast(g)
    g.js("l8kod.value=LOGIN8.state().code"); l8(g, 'DOĞRULA')
    assert g.js("LOGIN8.state().cur") == 'olustu'
    l8(g, 'OYUNA BAŞLA'); assert g.js("LOGIN8.state().cur") == 'ulke'   # surum-94: yeni oyuncuya önce ülke sorulur
    l8(g, 'ONAYLA'); assert g.js("LOGIN8.state().cur") == 'yukle' and g.js('!!save.country')
    g.wait(2800)
    assert g.js("[document.querySelector('.screen.show').id,save.name,save.pid>0,save.email]") == ['menu', 'Ali', True, 'ali@ornek.com']
    acc = g.js("JSON.parse(localStorage.getItem('bba_acc'))")
    assert len(acc) == 1 and '123456' not in str(acc), 'şifre açık saklanmamalı'
    g.js("show('login')"); l8(g, 'GİRİŞ YAP')
    g.js("l8u.value='ali';l8p.value='yanlis1'"); l8(g, 'GİRİŞ YAP'); g.wait(700)
    assert 'Hatalı' in toast(g) and g.js("LOGIN8.state().cur") == 'girisyap'
    g.js("l8u.value='ali@ornek.com';l8p.value='123456'"); l8(g, 'GİRİŞ YAP'); g.wait(3200)
    assert g.js("document.querySelector('.screen.show').id") == 'menu'
    no_errors(g)

def test_misafir_dil_ve_ses(game):
    g = game(init=TR)
    g.js("save.pid=0;save.name='';persist();show('login')"); g.wait(300)
    # dil: İngilizce seç → Dil Güncellendi → ana ekran İngilizce
    l8(g, 'Dil'); g.js("document.querySelector('#login .l8row[data-l=en]').click()"); g.wait(100)
    assert g.js("document.querySelector('#login .l8m .l8ttl').textContent") == 'DİL SEÇ'   # surum-98: başlık hep DİL SEÇ; seçili satır işaretli
    assert g.js("document.querySelector('#login .l8row.l8sel').dataset.l") == 'en'
    l8(g, 'ONAYLA')
    assert 'LANGUAGE UPDATED' in g.js("document.querySelector('#login .l8m').textContent")
    l8(g, 'OK'); assert g.js("LOGIN8.state().cur") == 'main'
    assert 'LOG IN' in g.js("document.querySelector('#login .l8').textContent")
    assert g.js("localStorage.getItem('bba_lang')") == 'en'
    # ses: hepsini kapat + kaydet
    l8(g, 'Ses'); l8(g, 'Mute All Sounds'); l8(g, 'SAVE')
    assert g.js("save.set.mute") is True and g.js("LOGIN8.state().cur") == 'main'
    l8(g, 'Ses'); l8(g, 'Mute All Sounds'); l8(g, 'SAVE'); assert g.js("save.set.mute") is False
    # misafir: pencere → devam → yükleme → menü
    g.js("LOGIN8.setLang('tr')")
    l8(g, 'MİSAFİR OLARAK OYNA'); assert g.js("LOGIN8.state().cur") == 'misafir'
    l8(g, 'MİSAFİR OLARAK DEVAM ET'); g.wait(600)
    assert g.js("LOGIN8.state().cur") == 'ulke'; l8(g, 'ONAYLA'); g.wait(2900)   # surum-94: ülke seçimi
    assert g.js("[document.querySelector('.screen.show').id,/^Misafir\\d{4}$/.test(save.name)]") == ['menu', True]
    no_errors(g)

def test_login8_14_dilde_yazilar_tasmaz(game):
    """Her dilde her penceredeki canlı yazılar kutusuna sığar (uzun çeviri küçülür, taşmaz)."""
    g = game()
    g.js("save.pid=0;persist();show('login')"); g.wait(300)
    bad = g.js("""(()=>{const bad=[];const L=['en','de','es','fr','id','it','pt','pb','ru','tr','ja','ko','hi','vi'];
      const W=['main','girisyap','sifre','gonderildi','uye','kosul','dogrula','olustu','misafir','diger','dil','dilok','ses'];
      for(const l of L){LOGIN8.setLang(l);
        for(const w of W){if(w!=='main')LOGIN8.open(w);LOGIN8.fitAll();
          document.querySelectorAll('#login .l8 .l8t').forEach(t=>{if(!t.offsetParent)return;const s=t.firstChild;
            if(s.scrollWidth>t.clientWidth+3||s.offsetHeight>t.clientHeight+3)bad.push(l+'/'+w+': '+t.textContent.slice(0,30));});}}
      LOGIN8.setLang('tr');return bad;})()""")
    assert not bad, bad[:10]
    no_errors(g)

def test_ana_menu_dugmeleri(game):
    g = game(); g.login()
    g.js("show('menu')"); g.wait(300)
    assert g.js("document.querySelector('#menu .m7').textContent").count('Test') >= 1
    for lab, scr in [('Masalar', 'tbl6'), ('Mağaza', 'shop6'), ('Arkadaşlar', 'priv'), ('İstakalar', 'cues')]:
        g.js("show('menu')"); g.wait(150); ui(g, lab); g.wait(250)
        assert g.js("document.querySelector('.screen.show').id") == scr, lab
    for lab, scr in [('8 Top', 'rooms'), ('Turnuva', 'events')]:
        g.js("show('menu')"); g.wait(150)
        g.js(f"[...document.querySelectorAll('#menu .m7c')].find(b=>b.getAttribute('aria-label')=={lab!r}).click()"); g.wait(250)
        assert g.js("document.querySelector('.screen.show').id") == scr, lab
    g.js("show('menu')"); ui(g, 'Ayarlar'); g.wait(300)
    assert g.js("!!document.querySelector('.st4')")
    no_errors(g)

def test_masalar_secimi(game):
    g = game(); g.login()
    g.js("openTables6()"); g.wait(500)
    n = g.js("document.querySelectorAll('#tbl6 .v6C').length")
    assert n == g.js("TABLES.length")
    g.js("[...document.querySelectorAll('#tbl6 .v6C')].find(c=>c.dataset.id==='t_lav').click()"); g.wait(200)
    assert 'LAV' in g.js("document.querySelector('#tbl6 .v6').textContent")
    assert g.js("save.table") != 't_lav'   # önizleme seçmez
    g.js("[...document.querySelectorAll('#tbl6 .v6C')].find(c=>c.dataset.id==='t_lav').querySelector('.v6pl').click()"); g.wait(200)
    assert g.js("save.table") == 't_lav'
    assert g.js("document.querySelectorAll('#tbl6 .v6Top').length") == n + 1
    no_errors(g)

def test_gunluk_hediye_ve_sandik(game):
    g = game(); g.login()
    g.js("openShop6('ozel')"); c0 = g.js("save.coins")
    g.js("V6API.claimGift()"); g.wait(1500); g.js("closeDlg()")
    assert g.js("save.coins") - c0 == 10000
    c1 = g.js("save.coins"); g.js("V6API.claimGift()"); g.wait(300)
    assert g.js("save.coins") == c1, 'günlük hediye iki kez alındı'
    g.js("openDailyChest()"); g.wait(1500); g.js("closeDlg()")
    assert g.js("save.g6.chest>0")
    no_errors(g)


def test_pot_cipi_yeni_gorsel_ve_bahse_gore_miktar(game):
    """surum-78 (G-01): maç ekranında pot kutusu Furkan'ın yeni çip görseli; miktar odanın ödülü."""
    g = game(fast=0.25); g.login()
    g.js("startRoom(ROOMS[16])"); g.page.wait_for_function("document.querySelector('#stake .hpile')", timeout=20000)
    assert 'ab5caad93a35' in g.js("getComputedStyle(document.querySelector('#stake .hpile')).backgroundImage")
    assert g.js("document.querySelector('#stake .hpv').textContent") == g.js("fmt(ROOMS[16].prize)") == '500M'
    no_errors(g)

def test_amblem_giris_efekti_ve_simgeler():
    """surum-78 (G-02): giriş efekti yeni amblemi kullanır; Android simgeleri doğru boyutta ve saydam."""
    import pathlib
    from PIL import Image
    root = pathlib.Path(__file__).resolve().parent.parent
    html = (root / 'index.html').read_text(encoding='utf-8')
    assert 'id="inImg" alt="" decoding="async" src="a/31f842b3c833.webp"' in html
    assert (root / 'a' / '31f842b3c833.webp').exists()
    for k, f in {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}.items():
        d = root / 'native' / 'res' / f'mipmap-{k}'
        for n, dp in [('ic_launcher', 48), ('ic_launcher_round', 48), ('ic_launcher_foreground', 108), ('ic_launcher_background', 108)]:
            im = Image.open(d / f'{n}.png')
            assert im.size == (round(dp * f),) * 2, (k, n, im.size)
        fg = Image.open(d / 'ic_launcher_foreground.png')
        assert fg.mode == 'RGBA' and fg.getpixel((0, 0))[3] == 0  # köşeler saydam (maskede kesilmesin)
        # G-04: amblem simgenin içinde tam (9 ve 10 dairede kesilmez); arka plan amblemin mavi çuhası
        assert fg.getpixel((fg.width // 2, fg.height // 2))[3] == 255
    for x in ['ic_launcher.xml', 'ic_launcher_round.xml']:
        assert '@mipmap/ic_launcher_background' in (root / 'native/res/mipmap-anydpi-v26' / x).read_text()


def test_menu7_kaydirma_ve_kartlar(game):
    g = game(); g.login(); g.js("show('menu')"); g.wait(300)
    assert g.js("document.querySelectorAll('#menu .m7c').length") == 7
    assert g.js("getComputedStyle(document.querySelector('#menu .v6')).display") == 'none'
    vp = "document.querySelector('#menu .m7vp')"
    assert g.js(f"{vp}.scrollLeft") == 0
    ui(g, 'Sağa Kaydırın'); g.wait(1200)
    assert abs(g.js(f"{vp}.scrollLeft") - 876) < 2
    assert g.js("document.querySelector('#menu [aria-label=\"Sola Kaydır\"]').classList.contains('off')") is False
    ui(g, 'Sola Kaydır'); g.wait(1200)
    assert g.js(f"{vp}.scrollLeft") < 2
    for lab in ['Snooker', '3 Bant']:  # 10 Top artık oynanıyor (test_on_top)
        g.js(f"[...document.querySelectorAll('#menu .m7c')].find(b=>b.getAttribute('aria-label')=={lab!r}).click()"); g.wait(100)
        assert 'yakında' in g.js("(document.querySelector('#menu .v6tst')||{}).textContent||''"), lab
    no_errors(g)

def test_login8_dil_ses_ust_uste_geri_doner(game):
    """Denetçi bulgusu: Dil ve Ses pencereleri birbirinin üstünde açılınca geri tuşu döngüye girmemeli, ana ekrana inmeli."""
    g = game(init=TR)
    g.js("save.pid=0;persist();show('login')"); g.wait(300)
    for w in ['dil', 'ses', 'dil', 'ses']:
        g.js(f"LOGIN8.open('{w}')")
    g.js("bbaBack()"); g.wait(100)
    assert g.js("LOGIN8.state().cur") == 'main'
    no_errors(g)

def test_acilista_yukleme_ekrani_sonra_menu(game):
    """Furkan 3 Aralık: açılışta amblem efekti yok; her açılışta yükleme ekranı, sonra (giriş yapılmışsa) ana menü."""
    from conftest import URL
    g = game()
    g.login()
    g.page.goto(URL + '?boot=1'); g.page.wait_for_function("typeof save==='object'&&!!window.LOGIN8"); g.wait(900)
    assert g.js("!!document.querySelector('#intro .l8 .l8ybar') && !document.getElementById('inImg')"), 'açılışta yükleme ekranı olmalı'  # surum-94: kodla çizilen çubuk
    assert 'bağlanılıyor' in g.js("document.getElementById('intro').textContent") or 'server' in g.js("document.getElementById('intro').textContent")
    g.wait(2800)
    assert g.js("[!!document.getElementById('intro'),document.querySelector('.screen.show').id]") == [False, 'menu']
    no_errors(g)

def test_istakalar_silindi_sadece_baslangic(game):
    """Furkan 3 Aralık: bütün ıstakalar silindi, sadece Başlangıç kaldı (görev/ödül koduna dokunulmadı).
    surum-97: Efsanevi koleksiyonu eklendi (Sakura Katana; test sürümünde açık). surum-103: Kızıl Taç (Başlangıç'ın hemen altında)."""
    g = game()
    r = g.js("[ALL_CUES.map(c=>c.id),save.cues,save.cue]")
    assert r[0] == ['basic', 'lg_kizil', 'lg_sakura'] and sorted(r[1]) == ['basic', 'lg_kizil', 'lg_sakura'] and r[2] == 'basic', r
    g.js("show('menu');$('cueBtn')&&0"); no_errors(g)
