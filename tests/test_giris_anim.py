"""surum-93: giriş pencereleri — görselsiz kare yok (pencere, görselleri çözülene kadar gizli), ön yükleme, açılış/kapanış/geçiş animasyonu.
Furkan'ın videosunda her açılışta 1-2 kare yazılar görselsiz menünün üstüne basılıyordu; açılış/kapanış tek karedeydi."""
from conftest import no_errors

WINS = ['ulke', 'girisyap', 'sifre', 'gonderildi', 'uye', 'kosul', 'dogrula', 'olustu', 'misafir', 'diger', 'dil', 'dilok', 'ses']


def test_pencere_gorseli_hazir_olmadan_gorunmez_ve_animasyon(game):
    g = game(); g.login()
    g.js("show('login')"); g.wait(400)
    r = g.js(r"""(async()=>{const out={};const vis=m=>getComputedStyle(m).visibility!=='hidden';
      const L=document.querySelector('#login .l8');out.pnl=Object.keys(LOGIN8_ANIM.PNL).length;
      /* soğuk açılış (ön yükleme bitmeden): pencere hemen açılır ama görseller hazır olana kadar gizli */
      LOGIN8.open('girisyap');const m=[...L.querySelectorAll('.l8m')].pop();
      out.cold=[...m.querySelectorAll('img')].every(i=>i.complete&&i.naturalWidth)||!vis(m);
      await LOGIN8_ANIM.ready();await new Promise(r=>setTimeout(r,600));
      out.shown=vis(m)&&m.isConnected;const pz=m.querySelector('.l8pz');
      out.pz=!!pz&&pz.getAnimations().every(a=>a.playState==='finished')&&getComputedStyle(pz).opacity==='1';
      out.inPz=!!pz.querySelector('input')&&!!pz.querySelector('.l8h[aria-label="Kapat"]');
      /* her pencere: açıldığı anda ya görselleri hazır ya da gizli (görselsiz kare yok) */
      out.bad=[];for(const w of %s){LOGIN8.open(w);const n=[...L.querySelectorAll('.l8m')].pop();
        const ok=[...n.querySelectorAll('img')].every(i=>i.complete&&i.naturalWidth)||!vis(n);if(!ok)out.bad.push(w);
        await new Promise(r=>setTimeout(r,450));if(!vis(n))out.bad.push(w+':gizli kaldı');}
      /* pencereden pencereye: eski katman söner ve silinir, tek pencere kalır */
      await new Promise(r=>setTimeout(r,500));out.layers=L.querySelectorAll('.l8m').length;
      /* kapat: animasyonla silinir */
      L.querySelector('.l8m .l8h[aria-label="Kapat"]').click();out.closing=L.querySelectorAll('.l8m').length;
      await new Promise(r=>setTimeout(r,600));out.closed=L.querySelectorAll('.l8m').length;
      return out;})()""" % WINS)
    assert r['pnl'] == 12, r  # ölçülen panel çerçeveleri (ulke, dil çerçevesini kullanır)
    assert r['cold'] and r['shown'] and r['pz'] and r['inPz'], r
    assert r['bad'] == [], r
    assert r['layers'] == 1, r
    assert r['closing'] == 1 and r['closed'] == 0, r     # kapanış anında hâlâ (sönerek) duruyor, sonra siliniyor
    no_errors(g)


def test_yukleme_ekrani_gorunur_ve_menuye_gecer(game):
    """open() dışından açılan pencere (misafir girişi → yükleme ekranı) de gösterilir; önceki pencere söner, sonra menü açılır."""
    g = game(); g.js("save.pid=0;save.country='TR';persist();show('login')"); g.wait(400)  # ülke daha önce seçilmiş
    g.js("LOGIN8.open('misafir')"); g.wait(600)
    g.js("""(()=>{const b=[...document.querySelectorAll('#login .l8m .l8pz .l8h')].find(x=>!/Kapat|Ses|Dil/.test(x.getAttribute('aria-label')));b.click();})()""")
    g.wait(700)
    r = g.js("""(()=>{const y=document.querySelector('#login .l8m[data-k="yukle"]');return {y:!!y,vis:!!y&&getComputedStyle(y).visibility!=='hidden'&&+getComputedStyle(y).opacity>0.9,
      layers:document.querySelectorAll('#login .l8m').length}})()""")
    assert r['y'] and r['vis'] and r['layers'] == 1, r
    g.page.wait_for_function("document.querySelector('.screen.show')&&document.querySelector('.screen.show').id==='menu'", timeout=8000)
    no_errors(g)


def test_sabit_arka_plan_ve_kodla_cizim(game):
    """surum-94: salon tek sabit görsel; pencere açılınca değişmez. Pencere görseli yok, panel/kutu/düğme kodla çizilir; ana menü söner."""
    g = game(); g.js("save.pid=0;persist();show('login')"); g.wait(500)
    r = g.js(r"""(async()=>{const L=document.querySelector('#login .l8');const bg=L.querySelector(':scope>.l8bg').getAttribute('src');const out={bg,bad:[]};
      for(const w of ['girisyap','uye','ses','dil','ulke','misafir']){LOGIN8.open(w);await new Promise(r=>setTimeout(r,500));const m=[...L.querySelectorAll('.l8m')].pop();
        if(m.querySelector('img.l8bg'))out.bad.push(w+':pencere görseli var');
        if(!m.querySelector('.l8pn'))out.bad.push(w+':panel çizilmedi');
        if(!m.querySelector('.l8bt'))out.bad.push(w+':düğme çizilmedi');
        if(L.querySelector(':scope>.l8bg').getAttribute('src')!==bg)out.bad.push(w+':arka plan değişti');
        if(!L.classList.contains('l8modal'))out.bad.push(w+':ana menü sönmedi');
        const x=m.querySelector('.l8x');if(w!=='ulke'&&(!x||x.getBoundingClientRect().width>200))out.bad.push(w+':kapatma düğmesi');}
      LOGIN8.open('girisyap');await new Promise(r=>setTimeout(r,500));L.querySelector('.l8m:not(.l8gone) .l8h[aria-label="Kapat"]').click();await new Promise(r=>setTimeout(r,500));
      out.modalAfter=L.classList.contains('l8modal');out.mainTiles=L.querySelectorAll(':scope>.l8tl').length;out.pills=L.querySelectorAll(':scope>.l8soc8').length;
      out.tops=L.querySelectorAll(':scope>.l8tb').length;out.ver=L.querySelector(':scope>.l8ver').textContent;
      out.oldImgs=[...document.querySelectorAll('#login .l8 img.l8bg')].length-1;  /* tek tam ekran görsel: sabit salon */
      return out;})()""")
    assert r['bad'] == [] and r['modalAfter'] is False, r
    assert r['mainTiles'] == 3 and r['pills'] == 3 and r['tops'] == 2 and r['ver'].startswith('v1.0.'), r
    assert r['oldImgs'] == 0, r
    no_errors(g)


def test_ulke_secimi_yeni_oyuncuda_bir_kez(game):
    """surum-94: misafir/üye ilk girişte ülke sorulur (telefondan tahmin seçili gelir), aranır, kaydedilir; ikinci girişte sorulmaz."""
    g = game(); g.js("save.pid=0;delete save.country;delete save.countryT;persist();show('login')"); g.wait(400)
    g.js("LOGIN8.open('misafir')"); g.wait(600)
    g.js("[...document.querySelectorAll('#login .l8m .l8pz .l8h')].find(x=>!/Kapat|Ses|Dil/.test(x.getAttribute('aria-label'))).click()"); g.wait(700)
    r = g.js("""(()=>({cur:LOGIN8.state().cur,sel:(document.querySelector('#login .l8list .l8row.l8sel')||{}).dataset,n:document.querySelectorAll('#login .l8list .l8row').length,
      guess:BBA_ULKE.guess()}))()""")
    assert r['cur'] == 'ulke' and r['n'] > 200 and r['sel'] and r['sel']['c'] == r['guess'], r
    assert g.js("LOGIN8.state().cur") == 'ulke'      # (surum-98: geri tuşu = ✕ → tahminle devam; test_bayrak7)
    g.page.fill('#l8uq', 'jap'); g.wait(200)
    names = g.js("[...document.querySelectorAll('#login .l8list .l8row')].map(r=>r.dataset.c)")
    assert 'JP' in names and len(names) < 6, names
    g.js("[...document.querySelectorAll('#login .l8list .l8row')].find(r=>r.dataset.c==='JP').click()")
    g.js("[...document.querySelectorAll('#login .l8m:not(.l8gone) .l8pz .l8h')].find(x=>!/Kapat|Ses|Dil|Yukarı|Aşağı/.test(x.getAttribute('aria-label'))).click()")  # tek büyük düğme: ONAYLA
    g.wait(500)
    r = g.js("({c:save.country,t:!!save.countryT,cur:LOGIN8.state().cur,can:BBA_ULKE.canChange()})")
    assert r == {'c': 'JP', 't': True, 'cur': 'yukle', 'can': False}, r
    g.page.wait_for_function("document.querySelector('.screen.show').id==='menu'", timeout=8000)
    # ikinci misafir girişi: ülke tekrar sorulmaz
    g.js("save.pid=0;persist();show('login')"); g.wait(400); g.js("LOGIN8.open('misafir')"); g.wait(600)
    g.js("[...document.querySelectorAll('#login .l8m:not(.l8gone) .l8pz .l8h')].find(x=>!/Kapat|Ses|Dil/.test(x.getAttribute('aria-label'))).click()"); g.wait(500)
    assert g.js("LOGIN8.state().cur") == 'yukle'
    no_errors(g)


def test_ulke_penceresi_14_dilde_tasmaz(game):
    g = game(); g.js("save.pid=0;persist();show('login')"); g.wait(300)
    bad = g.js("""(()=>{const bad=[];for(const l of ['en','de','es','fr','id','it','pt','pb','ru','tr','ja','ko','hi','vi']){LOGIN8.setLang(l);LOGIN8.open('ulke');LOGIN8.fitAll();
        document.querySelectorAll('#login .l8m:not(.l8gone) .l8t').forEach(t=>{const s=t.firstChild;if(s.scrollWidth>t.clientWidth+3||s.offsetHeight>t.clientHeight+3)bad.push(l+': '+t.textContent.slice(0,30));});
        const n=document.querySelector('#login .l8m:not(.l8gone) .l8list .l8row .l8nm');if(!n||!n.textContent.trim())bad.push(l+': ülke adı yok');}
      LOGIN8.setLang('tr');return bad;})()""")
    assert not bad, bad[:10]
    no_errors(g)
