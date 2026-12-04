"""surum-93: giriş pencereleri — görselsiz kare yok (pencere, görselleri çözülene kadar gizli), ön yükleme, açılış/kapanış/geçiş animasyonu.
Furkan'ın videosunda her açılışta 1-2 kare yazılar görselsiz menünün üstüne basılıyordu; açılış/kapanış tek karedeydi."""
from conftest import no_errors

WINS = ['girisyap', 'sifre', 'gonderildi', 'uye', 'kosul', 'dogrula', 'olustu', 'misafir', 'diger', 'dil', 'dilok', 'ses']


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
    assert r['pnl'] == 12, r
    assert r['cold'] and r['shown'] and r['pz'] and r['inPz'], r
    assert r['bad'] == [], r
    assert r['layers'] == 1, r
    assert r['closing'] == 1 and r['closed'] == 0, r     # kapanış anında hâlâ (sönerek) duruyor, sonra siliniyor
    no_errors(g)


def test_yukleme_ekrani_gorunur_ve_menuye_gecer(game):
    """open() dışından açılan pencere (misafir girişi → yükleme ekranı) de gösterilir; önceki pencere söner, sonra menü açılır."""
    g = game(); g.js("save.pid=0;persist();show('login')"); g.wait(400)
    g.js("LOGIN8.open('misafir')"); g.wait(600)
    g.js("""(()=>{const b=[...document.querySelectorAll('#login .l8m .l8pz .l8h')].find(x=>!/Kapat|Ses|Dil/.test(x.getAttribute('aria-label')));b.click();})()""")
    g.wait(700)
    r = g.js("""(()=>{const y=document.querySelector('#login .l8m[data-k="yukle"]');return {y:!!y,vis:!!y&&getComputedStyle(y).visibility!=='hidden'&&+getComputedStyle(y).opacity>0.9,
      layers:document.querySelectorAll('#login .l8m').length}})()""")
    assert r['y'] and r['vis'] and r['layers'] == 1, r
    g.page.wait_for_function("document.querySelector('.screen.show')&&document.querySelector('.screen.show').id==='menu'", timeout=8000)
    no_errors(g)
