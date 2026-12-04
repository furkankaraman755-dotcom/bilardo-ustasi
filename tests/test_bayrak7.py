"""surum-98 · bekleyen 7 madde: bayrak (profil/maç/sıralama), profilden ülke değiştirme (30 gün), dil/ülke satırları 110 px,
"DİL SEÇ" başlığı, ülke penceresinde ✕ (tahminle devam), "ÜYE OL", doğrula ekranı (soluk sayaç, parlak sıradaki kutu, "6" yalnız kalmaz)."""
from conftest import no_errors

TR = "localStorage.setItem('bba_lang','tr')"
SEL = "#login .l8m:not(.l8gone) .l8pz .l8h"


def test_ulke_x_tahminle_devam(game):
    g = game(init=TR); g.js("save.pid=0;delete save.country;delete save.countryT;persist();show('login')"); g.wait(400)
    g.js("LOGIN8.open('misafir')"); g.wait(600)
    g.js(f"[...document.querySelectorAll('{SEL}')].find(x=>!/Kapat|Ses|Dil/.test(x.getAttribute('aria-label'))).click()"); g.wait(700)
    r = g.js("""(()=>{const rows=[...document.querySelectorAll('#login .l8list .l8row')];const h=rows[0].getBoundingClientRect().height,
      L=document.querySelector('#login .l8list').getBoundingClientRect().height;return {cur:LOGIN8.state().cur,x:!!document.querySelector('#login .l8m:not(.l8gone) .l8x'),k:h/L}})()""")
    assert r['cur'] == 'ulke' and r['x'], r
    assert abs(r['k'] - 110 / 372) < .02, r           # satır 110 px (liste 372)
    # başka ülke seçip ✕: seçim değil tahmin kaydedilir, giriş sürer
    g.js("[...document.querySelectorAll('#login .l8list .l8row')].find(r=>r.dataset.c!==BBA_ULKE.guess()).click()")
    g.js("bbaBack()"); g.wait(500)                     # Android geri tuşu = ✕
    r = g.js("({c:save.country,g:BBA_ULKE.guess(),t:!!save.countryT,cur:LOGIN8.state().cur})")
    assert r['c'] == r['g'] and not r['t'] and r['cur'] == 'yukle', r   # ✕ ile tahmin: profilden hemen değiştirilebilir
    no_errors(g)


def test_dil_penceresi_baslik_ve_satir(game):
    g = game(init=TR); g.js("show('login')"); g.wait(300)
    out = {}
    for l, t in [('tr', 'DİL SEÇ'), ('en', 'SELECT LANGUAGE'), ('ja', '言語を選択')]:
        g.js(f"LOGIN8.setLang('{l}');LOGIN8.open('dil')"); g.wait(400)
        r = g.js("""(()=>{const m=[...document.querySelectorAll('#login .l8m:not(.l8gone)')].pop();const rows=[...m.querySelectorAll('.l8row')];
          rows[3].click();const ttl=m.querySelector('.l8ttl').textContent;const fs=parseFloat(getComputedStyle(m.querySelector('.l8ttl span,.l8ttl div')||m.querySelector('.l8ttl')).fontSize);
          const nm=rows[0].querySelector('.l8nm').getBoundingClientRect(),rw=rows[0].getBoundingClientRect();
          return {ttl,h:rw.height/(m.querySelector('.l8list').getBoundingClientRect().height/469),inside:nm.bottom<=rw.bottom+1&&nm.top>=rw.top-1}})()""")
        out[l] = r
        assert r['ttl'].strip() == t, r                # seçim değişse de başlık sabit
        assert abs(r['h'] - 110) < 2 and r['inside'], r
    g.js("LOGIN8.setLang('tr')")
    assert g.js("LOGIN8.state().lang") == 'tr'
    no_errors(g)


def test_uye_ol_buyuk_harf_ve_dogrula(game):
    g = game(init=TR); g.js("show('login')"); g.wait(300); g.js("LOGIN8.setLang('tr');LOGIN8.open('girisyap')"); g.wait(400)
    assert 'ÜYE OL' in g.js("document.querySelector('#login .l8m:not(.l8gone) .l8lnk:last-of-type, #login .l8m:not(.l8gone) .l8lnk').parentElement.textContent")
    g.js("LOGIN8.open('dogrula')"); g.wait(400)
    r = g.js("""(()=>{const m=[...document.querySelectorAll('#login .l8m:not(.l8gone)')].pop();const cd=[...m.querySelectorAll('.l8cd')];
      const t=[...m.querySelectorAll('.l8tx')].find(x=>/\\(00:/.test(x.textContent));
      const d=[...m.querySelectorAll('.l8tx')].find(x=>/6 haneli|6\\u00a0haneli/.test(x.textContent));
      return {nx:cd.map(c=>c.classList.contains('nx')),op:t?getComputedStyle(t).opacity:null,nw:!!(d&&d.querySelector('span[style*="nowrap"]'))}})()""")
    assert r['nx'] == [True, False, False, False, False, False], r
    assert r['op'] is not None and float(r['op']) < .6 and r['nw'], r
    g.page.fill('#l8kod', '12'); g.wait(100)
    nx = g.js("[...[...document.querySelectorAll('#login .l8m:not(.l8gone)')].pop().querySelectorAll('.l8cd')].map(c=>c.classList.contains('nx'))")
    assert nx == [False, False, True, False, False, False], nx
    no_errors(g)


def test_bayrak_profil_mac_siralama(game):
    g = game(init=TR); g.login(); g.js("show('menu')"); g.js("save.country='DE';save.countryT=Date.now()-5*864e5;persist()")
    # profil: bayrak + kalan gün (25), değiştirilemez
    g.js("openProfile()"); g.wait(300)
    r = g.js("""(()=>{const P=document.getElementById('pf4');return {fl:P.querySelector('.pf4Fl').textContent,ul:P.querySelector('#pfUl').textContent}})()""")
    assert r['fl'] == '🇩🇪' and '25 gün' in r['ul'], r
    g.js("document.getElementById('pfUl').click()"); g.wait(200)
    assert g.js("!!document.getElementById('pf4')") and g.js("LOGIN8.state().cur") != 'ulke'
    g.js("document.getElementById('pf4').remove()")
    # 30 gün geçti: profilden ülke penceresi açılır, seçilir, profile dönülür
    g.js("save.countryT=Date.now()-31*864e5;openProfile()"); g.wait(300)
    assert 'değiştir' in g.js("document.getElementById('pfUl').textContent")
    g.js("document.getElementById('pfUl').click()"); g.wait(600)
    assert g.js("LOGIN8.state().cur") == 'ulke'
    g.js("[...document.querySelectorAll('#login .l8list .l8row')].find(r=>r.dataset.c==='DE').scrollIntoView()")
    g.page.fill('#l8uq', 'fran'); g.wait(200)
    g.js("[...document.querySelectorAll('#login .l8list .l8row')].find(r=>r.dataset.c==='FR').click()")
    g.js(f"[...document.querySelectorAll('{SEL}')].find(x=>!/Kapat|Ses|Dil|Yukarı|Aşağı/.test(x.getAttribute('aria-label'))).click()"); g.wait(500)
    r = g.js("({c:save.country,left:BAYRAK7.left(),pf:!!document.getElementById('pf4'),scr:document.querySelector('.screen.show').id,fl:(document.querySelector('#pf4 .pf4Fl')||{}).textContent})")
    assert r['c'] == 'FR' and r['left'] == 30 and r['pf'] and r['scr'] == 'menu' and r['fl'] == '🇫🇷', r
    # profilden açılan pencerede ✕: ülke değişmez, profile döner
    g.js("save.countryT=Date.now()-31*864e5;document.getElementById('pf4').remove();openProfile()"); g.wait(200)
    g.js("document.getElementById('pfUl').click()"); g.wait(600)
    g.js("LOGIN8.open('ses')"); g.wait(300); g.js("bbaBack()"); g.wait(400)   # Ses penceresinden dönünce mod korunur (denetçi)
    assert g.js("LOGIN8.state().cur") == 'ulke'
    g.js("bbaBack()"); g.wait(400)
    assert g.js("({c:save.country,pf:!!document.getElementById('pf4')})") == {'c': 'FR', 'pf': True}
    g.js("document.getElementById('pf4').remove()")
    # maç: oyuncunun ve rakibin bayrağı isim yanında; 2 kişilik oyunda yok
    g.js("startGame('ai','easy',{kind:'match',room:ROOMS[1],game:'8',label:'t'})"); g.wait(300)
    r = g.js("({a:[...document.querySelectorAll('#p0 .b7fl')].map(x=>x.textContent),b:[...document.querySelectorAll('#p1 .b7fl')].map(x=>x.textContent),cc:OPP.cc,f:BBA_ULKE.flag(OPP.cc)})")
    assert r['a'] == ['🇫🇷'] and r['cc'] and r['b'] == [r['f']], r
    g.js("updateHud()"); assert g.js("document.querySelectorAll('#p0 .b7fl').length") == 1
    g.js("leaveGame&&leaveGame()"); g.js("startGame('2p',null,{kind:'2p',game:'8'})"); g.wait(200)
    assert g.js("document.querySelectorAll('#game .b7fl').length") == 0
    g.js("clearTimeout(aiTimer);leaveGame&&leaveGame()")
    # sıralama
    g.js("openLead&&openLead()"); g.wait(300)
    assert g.js("document.querySelector('#ldMe .mt b').textContent").startswith('🇫🇷')
    no_errors(g)


def test_ana_ekranda_bayrak(game):
    """surum-99: ana ekranda ismin yanında bayrak; kayıtta ülke yoksa (eski oyuncu) telefondan tahmin edilen ülke."""
    g = game(init=TR); g.login(); g.js("save.country='DE';persist();show('menu')"); g.wait(1300)
    r = g.js("""(()=>{const n=document.querySelector('#menu .m7nm');const a=getComputedStyle(n,'::after');return {fl:n.dataset.fl,c:a.content,w:n.getBoundingClientRect().width}})()""")
    assert r['fl'] == '🇩🇪' and '🇩🇪' in r['c'], r
    g.js("delete save.country;persist();MENU7.refresh()"); g.wait(200)
    assert g.js("document.querySelector('#menu .m7nm').dataset.fl") == g.js("BBA_ULKE.flag(BBA_ULKE.guess())")
    g.js("startGame('ai','easy',{kind:'match',room:ROOMS[1],game:'8',label:'t'})"); g.wait(300)
    assert g.js("[...document.querySelectorAll('#p0 .b7fl')].map(x=>x.textContent)") == [g.js("BBA_ULKE.flag(BBA_ULKE.guess())")]
    no_errors(g)


def test_uzun_isimde_bayrak_tasmaz(game):
    """surum-100 (Not 3): ana ekranda 14 harflik geniş isim kısalır (…), bayrak isim kutusunun içinde kalır."""
    g = game(init=TR); g.login(); g.js("save.name='WWWWWWWWWWWWWW';save.country='TR';persist();show('menu')"); g.wait(1300)
    r = g.js("""(()=>{const n=document.querySelector('#menu .m7nm'),s=n.querySelector('.m7nt'),a=n.getBoundingClientRect(),b=s.getBoundingClientRect();
      return {txt:s.textContent,cut:s.scrollWidth>s.clientWidth,room:a.right-b.right,h:a.height,fl:getComputedStyle(n,'::after').content}})()""")
    assert r['txt'] == 'WWWWWWWWWWWWWW' and r['cut'], r          # isim kısaldı (…)
    assert r['room'] > r['h'] * .6 and '🇹🇷' in r['fl'], r       # bayrağa kutunun içinde yer kaldı
    g.js("save.name='Ali';persist();MENU7.refresh()"); g.wait(100)
    assert g.js("document.querySelector('#menu .m7nm .m7nt').textContent") == 'Ali'
    no_errors(g)
