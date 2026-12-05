"""surum-110 (Furkan): efsanevi ıstakalar (Kızıl Taç, Sakura Katana) şansla (kutu/sandık) çıkmaz; sezon ödülü, turnuva şampiyonluğu,
uzun başarım ile kazanılır; mağazadan sabit çip fiyatına alınır. Yayın hâlinde (test kilitleri kapalı) denenir."""
from conftest import Game, no_errors
from test_devmode import yayin_dosyasi

EFS = "EFS_CUES.map(c=>c.id)"


def yayin(browser):
    g = Game(browser)
    g.page.goto(yayin_dosyasi()); g.page.wait_for_function("typeof save==='object'&&!!window.bbaReport"); g.wait(1200)
    g.js("save.name='Yeni';save.pid=1;persist()")
    assert g.js("TEST_UNLOCK") is False
    return g


def test_kutu_ve_sandiktan_cikmaz(game):
    g = game(); g.login()
    r = g.js("""()=>{const efs=new Set(EFS_CUES.map(c=>c.id)),seen=new Set();
      for(let i=0;i<400;i++)for(const r of [1,2,3])for(const it of boxLoot(r))if(it.cue)seen.add(it.cue.id);
      for(let i=0;i<200;i++)for(const t of [0,1,2,3]){const L=chestLoot(t);JSON.stringify(L).replace(/"id":"([^"]+)"/g,(_,x)=>{seen.add(x);return '';});}
      return {bad:[...seen].filter(x=>efs.has(x)),box:BOX_CUES.some(c=>efs.has(c.id))}}""")
    assert r == {'bad': [], 'box': False}, r
    no_errors(g)


def test_magazadan_sabit_cip_fiyati(browser):
    g = yayin(browser)
    try:
        g.js("save.coins=EFS_PRICE-1;persist();show('cues');cueTab='efs';renderCues()"); g.wait(300)
        r = g.js("""()=>{const row=[...document.querySelectorAll('#cueList .cr')].find(r=>{const c=r.querySelector('canvas.cqStd');return c&&c._cue&&c._cue.id==='lg_kizil';});
          const b=row.querySelector('.ca button');return {t:b.textContent,dis:b.disabled}}""")
        assert r['dis'] is False and '5B' in r['t'], r
        g.js("efsBuy(cueById('lg_kizil'))")
        assert g.js("save.cues.includes('lg_kizil')") is False                    # para yetmez
        g.js("save.coins=EFS_PRICE+7;persist();efsBuy(cueById('lg_kizil'))")
        assert g.js("[save.cues.includes('lg_kizil'),save.coins,save.cue]") == [True, 7, 'lg_kizil']
        g.js("efsBuy(cueById('lg_kizil'))")
        assert g.js("save.coins") == 7                                              # iki kez ödenmez
        no_errors(g)
    finally:
        g.close()


def test_sezon_turnuva_basarim(browser):
    g = yayin(browser)
    try:
        # sezon: dönemi Astra'da bitir → Kızıl Taç; Novice'te bitirmek bir şey vermez
        r = g.js("""()=>{const g=lgState();g.pts=LEAGUES.find(L=>L.n==='Novice').min;g.sid=lgSid()-1;lgTick();const a=save.cues.filter(c=>c.startsWith('lg_'));
          g.pts=LEAGUES.find(L=>L.n===EFS_SEASON_LG).min;g.sid=lgSid()-1;g.paid=g.paid.filter(x=>x!==g.sid);const m=lgTick();
          return {a,b:save.cues.filter(c=>c.startsWith('lg_')),m,inbox:save.inbox[0].t}}""")
        assert r['a'] == [] and r['b'] == ['lg_kizil'] and 'Kızıl Taç' in r['m'] and 'Efsanevi' in r['inbox'], r
        # turnuva: 10. şampiyonlukta sıradaki (Sakura)
        r = g.js("""()=>{save.st.tours=EFS_TOUR_N-2;track('tour',1);const a=save.cues.includes('lg_sakura');track('tour',1);return [a,save.cues.includes('lg_sakura')]}""")
        assert r == [False, True], r
        # başarım: hepsi alınmışken 500 galibiyet efsanevi veremez ama elmas verir; yeni kayıtta Kızıl Taç verir
        r = g.js("""()=>{save.wins=EFS_WINS_N;const a=ACH.find(x=>x.id==='efsw');const g0=save.gems;const t=give(a.tiers[0][1]);return {t,dg:save.gems-g0}}""")
        assert r['dg'] == 50, r
        g.js("save.cues=save.cues.filter(c=>c!=='lg_kizil');persist()")
        r = g.js("""()=>{const a=ACH.find(x=>x.id==='efsw');const t=give(a.tiers[0][1]);return [t,save.cues.includes('lg_kizil')]}""")
        assert r[1] is True and 'Kızıl Taç' in r[0], r
        no_errors(g)
    finally:
        g.close()
