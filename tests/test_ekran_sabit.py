"""surum-102 (Not 5, Not 6): ekranlar sabit. Masalar ekranında kart şeridi kayınca ekran kaymaz (sağda siyah yok);
ekranlar aşağı-yukarı çekilince oynamaz; sadece kart şeridi/listeler kendi içinde kayar."""
from conftest import no_errors


def test_masalar_ekrani_sabit_serit_kayar(game):
    g = game(w=873, h=393); g.login(); g.js("show('menu')"); g.wait(600); g.js("openTables6()"); g.wait(800)
    r = g.js("""(()=>{const S=document.getElementById('tbl6'),row=S.querySelector('.v6Row'),cs=getComputedStyle(S);
      S.scrollLeft=500;S.scrollTop=300;row.lastElementChild&&row.lastElementChild.scrollIntoView({inline:'end'});
      return {ov:cs.overflowX+'/'+cs.overflowY,ob:cs.overscrollBehaviorX,sl:S.scrollLeft,st:S.scrollTop,row:row.scrollLeft,max:row.scrollWidth-row.clientWidth}})()""")
    assert r['ov'] == 'clip/clip' and r['ob'] == 'none', r
    assert r['sl'] == 0 and r['st'] == 0, r                        # ekran kaymaz (sağda siyah alan yok)
    assert r['row'] > 0 and r['max'] > 0, r                         # kart şeridi kendi içinde kayar
    # gerçek parmak hareketi: şeridin sonunda sağa itmeye devam et, sonra ekranı aşağı-yukarı çek
    box = g.page.locator('#tbl6 .v6Row').bounding_box()
    y = box['y'] + box['height'] / 2
    for _ in range(3):
        g.page.mouse.move(box['x'] + box['width'] - 10, y); g.page.mouse.down()
        g.page.mouse.move(box['x'] + 10, y, steps=8); g.page.mouse.up()
    g.page.mouse.wheel(4000, 0); g.page.mouse.wheel(0, 3000); g.page.mouse.wheel(0, -3000); g.wait(300)
    r = g.js("""(()=>{const S=document.getElementById('tbl6'),v=S.querySelector('.v6').getBoundingClientRect();
      return {sl:S.scrollLeft,st:S.scrollTop,x:v.x,right:v.right,w:innerWidth,sx:scrollX,sy:scrollY}})()""")
    assert r['sl'] == 0 and r['st'] == 0 and r['sx'] == 0 and r['sy'] == 0, r
    assert abs(r['x']) < 1 and r['right'] >= r['w'] - 1, r          # tasarım ekranı tam ekran, sağda boşluk yok
    no_errors(g)


def test_butun_ekranlar_lastik_kaymasi_yok(game):
    g = game(w=873, h=393); g.login(); g.js("show('menu')"); g.wait(600)
    r = g.js("""(()=>{const out={};for(const s of document.querySelectorAll('.screen'))out[s.id]=getComputedStyle(s).overscrollBehaviorY;
      out.html=getComputedStyle(document.documentElement).overscrollBehaviorY;out.body=getComputedStyle(document.body).overscrollBehaviorY;return out})()""")
    assert all(v == 'none' for v in r.values()), r
    for scr in ('menu', 'login', 'lead', 'shop', 'cues', 'rooms'):
        g.js(f"show('{scr}')"); g.wait(300); g.page.mouse.wheel(0, 2500); g.page.mouse.wheel(1500, 0); g.wait(150)
        r = g.js("(()=>{const S=document.querySelector('.screen.show');return {id:S.id,sx:scrollX,sy:scrollY,d:document.scrollingElement.scrollTop+document.scrollingElement.scrollLeft,h:S.scrollLeft===0&&S.scrollTop===0}})()")
        assert r['sx'] == 0 and r['sy'] == 0 and r['d'] == 0 and r['h'], r
    no_errors(g)
