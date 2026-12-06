"""surum-108 (Furkan, referans video): beyazın sapma çizgisi her zaman düz, temas normaline 90° (teğet), beyazın gideceği yana,
1,5 top çapı; falso, güç ve ıstakanın Nişan değeri değiştirmez; bantta biter; tam vuruşta çizilmez. Çizgi kalın kalır. Fizik değişmedi."""
from conftest import no_errors

D = 2 * 11.75
SET = r'''(o)=>{startGame('2p',null,{kind:'2p',game:'8'});const C=cueById(save.cue);C.nisan=o.n;
 for(const b of balls)if(b.id&&b.id!==3){b.pot=true;b.x=-999;b.y=-999;}const t=balls.find(b=>b.id===3);t.x=o.tx;t.y=o.ty;cue.x=o.cx;cue.y=o.cy;
 turn=0;ballInHand=false;moving=false;over=false;spinX=0;spinY=0;cueElev=0;_aimC=null;_cgC=null;show('game');
 aim=aimDraw=Math.atan2(t.y+(o.off||0)*R-cue.y,t.x-cue.x);return 1;}'''
STUB = r'''(o)=>{spinX=o.sx||0;spinY=o.sy||0;power=o.pw||0;if(o.n!=null)cueById(save.cue).nisan=o.n;aimStubLast=null;drawAim();
 const s=aimStubLast,tp=aimTrace(Math.cos(aimDraw),Math.sin(aimDraw),AIM_FULL),t=balls.find(b=>b.id===3);
 const nd=Math.hypot(t.x-tp.gx,t.y-tp.gy),nx=(t.x-tp.gx)/nd,ny=(t.y-tp.gy)/nd;spinX=spinY=0;power=0;
 if(!s||!s.length)return {n:s?0:-1};const dx=s[1][0]-s[0][0],dy=s[1][1]-s[0][1],l=Math.hypot(dx,dy);
 return {n:2,s,len:l,dotn:(dx*nx+dy*ny)/l,fwd:(dx*Math.cos(aimDraw)+dy*Math.sin(aimDraw))/l,g:[tp.gx,tp.gy],post:tp.post};}'''


def test_kisa_duz_90_derece_ve_degismez(game):
    g = game(); g.login()
    for off in (.4, 1.0, -1.3):
        g.js(SET, {'n': 0, 'tx': 420, 'ty': 190, 'cx': 420 - 5 * D, 'cy': 190, 'off': off})
        base = g.js(STUB, {})
        assert base['n'] == 2 and abs(base['len'] - 1.5 * D) < 1e-6, base   # 1,5 çap
        assert abs(base['dotn']) < 1e-9, base                              # 90° teğet
        assert base['fwd'] > 0, base                                       # beyazın gideceği yana
        assert abs(base['s'][0][0] - base['g'][0]) < 1e-9                  # hayalet toptan başlar
        assert base['post'] is None                                        # motor yolu çizilmiyor
        for o in ({'sy': -1}, {'sy': 1}, {'sx': .8, 'sy': .3}, {'pw': 100}, {'pw': 20}, {'n': 10}):
            r = g.js(STUB, o)
            assert max(abs(a - b) for p, q in zip(r['s'], base['s']) for a, b in zip(p, q)) < 1e-6, (o, r, base)  # falso / güç / Nişan değiştirmez
    no_errors(g)


def test_tam_vurusta_yok_bantta_biter(game):
    g = game(); g.login()
    g.js(SET, {'n': 0, 'tx': 420, 'ty': 190, 'cx': 420 - 5 * D, 'cy': 190, 'off': 0})
    assert g.js(STUB, {})['n'] == 0                                         # tam vuruş: teğet yok
    g.js(SET, {'n': 0, 'tx': 420, 'ty': 11.75 + 1.1 * D, 'cx': 420 - 6 * D, 'cy': 11.75 + 1.1 * D, 'off': -1.6})
    r = g.js(STUB, {})
    assert r['n'] == 2 and r['len'] < 1.5 * D - 1 and r['s'][1][1] >= 11.75 - 1e-6, r  # banda değince orada biter
    no_errors(g)


def test_kalkik_istakada_da(game):
    g = game(); g.login()
    g.js(SET, {'n': 5, 'tx': 420, 'ty': 190, 'cx': 420 - 5 * D, 'cy': 190, 'off': .3})  # surum-112: kavis hızlı oturur (kayma kısa) → .6/.5'te beyaz topu ıskalıyordu
    r = g.js(r"""()=>{cueElev=30;spinX=.3;aimStubLast=null;drawAim();const s=aimStubLast;cueElev=0;spinX=0;drawAim();return s;}""")
    assert r and len(r) == 2
    import math
    assert abs(math.hypot(r[1][0] - r[0][0], r[1][1] - r[0][1]) - 1.5 * D) < 1e-6, r
    no_errors(g)
