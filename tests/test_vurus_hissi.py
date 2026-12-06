"""surum-106: vuruş hissi — tekrarlanabilirlik, kayma→yuvarlanma, sabit yavaşlama, eşikte tam durma, doku dönüşü = yol/R,
ince ayar tekerleği 0,02°/px, güç çubuğu (sarı→kırmızı, başa dönünce iptal), debug mesafeleri (%25/%50/%100)."""
import math
from conftest import no_errors

SETUP = r'''()=>{startGame('2p',null,{kind:'2p',game:'8'});turn=0;ballInHand=false;moving=false;over=false;cueElev=0;shots=1;return 1;}'''


def test_ayni_vurus_birebir_ayni(game):
    """Aynı güç + açı + falso ile 10 vuruş: bütün topların son konumu birebir aynı (açış dahil)."""
    g = game(); g.login()
    res = g.js(r"""()=>{const out=[];for(let k=0;k<10;k++){startGame('2p',null,{kind:'2p',game:'8'});turn=0;ballInHand=false;over=false;cueElev=0;
      cue.x=TW*.25;cue.y=TH/2+7;aim=aimDraw=0.013;spinX=.3;spinY=-.4;power=73;shoot();
      for(let f=0;f<6000;f++){if(!stepFrame())break;}
      out.push(balls.map(b=>b.pot?'P':[b.x,b.y].join(':')).join('|')); /* dizilimde numaralar rastgele; konumlar birebir */}return out;}""")
    assert len(set(res)) == 1, res[:2]
    no_errors(g)


def test_kayma_yuvarlanma_sabit_yavaslama_tam_durma(game):
    g = game(); g.login(); g.js(SETUP)
    r = g.js(r"""()=>{for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}cue.x=60;cue.y=TH/2;aim=0;spinX=spinY=0;power=25;shoot();
      const v=[],slip=[];let d=0,px=cue.x,stopF=-1;
      for(let f=0;f<3000;f++){const mv=stepFrame();v.push(Math.hypot(cue.vx,cue.vy));slip.push(Math.hypot(cue.vx-cue.wx,cue.vy-cue.wy));d+=Math.abs(cue.x-px);px=cue.x;if(!mv){stopF=f;break;}}
      const x1=cue.x;for(let f=0;f<30;f++)stepFrame();
      return {v,slip,stopF,d,still:cue.x===x1&&cue.vx===0&&cue.vy===0,sd:shotDist(25).d*2*R,rr:ROLL_RES};}""")
    v, slip = r['v'], r['slip']
    assert slip[0] > 0.3 and slip[0] > slip[5]                         # önce kayıyor
    roll = next(i for i, s in enumerate(slip) if s <= 0.02)
    assert 1 <= roll < 25, roll                                        # kısa süre sonra saf yuvarlanma (surum-112: referans gibi 0,15–0,4 sn)
    dv = [v[i] - v[i + 1] for i in range(roll + 2, r['stopF'] - 3)]
    assert max(abs(x - r['rr']) for x in dv) < 1e-9, (min(dv), max(dv))  # sabit (doğrusal) yavaşlama
    assert r['still'] and r['stopF'] > 0                               # eşikte tam durur, titreme yok
    assert abs(r['d'] - r['sd']) < 0.5, r['d']                         # debug mesafesi = gerçek atış
    no_errors(g)


def test_doku_donusu_yol_bolu_yaricap(game):
    g = game(); g.login(); g.js(SETUP)
    r = g.js(r"""()=>{for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}cue.x=60;cue.y=TH/2;aim=0.7;spinX=spinY=0;power=30;shoot();
      for(let f=0;f<120;f++)stepFrame();const out=[];
      for(let k=0;k<5;k++){const M1=cue.M.slice(),x=cue.x,y=cue.y;stepFrame();const M2=cue.M;
        let tr=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++)tr+=M2[i*3+j]*M1[i*3+j];
        const ang=Math.acos(Math.max(-1,Math.min(1,(tr-1)/2)));out.push([ang,Math.hypot(cue.x-x,cue.y-y)/R]);}
      return out;}""")
    for ang, exp in r:
        assert exp > 0.01 and abs(ang - exp) < 0.02 * exp + 1e-6, r     # dönüş açısı = yol / yarıçap
    no_errors(g)


def test_ince_ayar_tekerlegi(game):
    g = game(); g.login(); g.js(SETUP); g.js("show('game');resize();save.set.prec=false;syncPrec();drawFine()"); g.wait(300)
    b = g.page.locator('#fine').bounding_box()
    a0 = g.js("aim"); off0 = g.js("fineOff")
    x, y = b['x'] + b['width'] / 2, b['y'] + b['height'] / 2 - 50
    p = g.page; cdp = p.context.new_cdp_session(p)
    def touch(t, yy):
        cdp.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if t == 'touchEnd' else [{'x': x, 'y': yy}]})
    touch('touchStart', y)
    for i in range(1, 11): touch('touchMove', y + 10 * i)
    touch('touchEnd', y + 100); g.wait(100)
    da = math.degrees(g.js("aim") - a0)
    assert abs(da - 2.0) < 0.15, da                                    # 100 px ≈ 2° (0,02°/px)
    assert g.js("fineOff") != off0                                      # çizgiler kayar
    no_errors(g)


def test_guc_cubugu_renk_ve_iptal(game):
    g = game(); g.login(); g.js(SETUP); g.js("show('game');resize();setMsg('')"); g.wait(300)
    col = g.js(r"""()=>{power=100;drawPbar();const c=$('pbar'),x=c.getContext('2d'),dpr=window.devicePixelRatio||1,w=c.width,h=c.height;
      const px=(yy)=>Array.from(x.getImageData(Math.round(w*.12),Math.round(h*yy),1,1).data);const r={top:px(.04),bot:px(.95)};power=0;drawPbar();return r;}""")
    assert col['top'][0] > 140 and col['top'][1] > 110 and col['top'][2] < 90, col  # üstte sarı
    assert col['bot'][0] > 120 and col['bot'][0] > 4 * col['bot'][1], col  # altta kırmızı
    b = g.page.locator('#pbar').bounding_box()
    x, y = b['x'] + b['width'] / 2, b['y'] + b['height'] * .2
    p = g.page; cdp = p.context.new_cdp_session(p)
    def touch(t, yy):
        cdp.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if t == 'touchEnd' else [{'x': x, 'y': yy}]})
    touch('touchStart', y)
    for i in range(1, 9): touch('touchMove', y + 15 * i)
    assert g.js("power") > 20
    for i in range(7, -1, -1): touch('touchMove', y + 15 * i)        # parmak başa geri
    touch('touchEnd', y); g.wait(150)
    assert g.js("!moving&&power===0"), 'vuruş iptal olmalı'
    assert 'iptal' in g.js("$('toast').textContent").lower()
    touch('touchStart', y)
    for i in range(1, 9): touch('touchMove', y + 15 * i)
    touch('touchEnd', y + 120); g.wait(150)
    assert g.js("moving"), 'çekip bırakınca vurmalı'
    no_errors(g)


def test_debug_mesafeleri(game):
    g = game(); g.login()
    r = g.js("()=>[25,50,100].map(p=>shotDist(p).d)")
    assert r[0] < r[1] < r[2] and r[0] > 1, r
    assert g.js("()=>[shotDist(50).d,shotDist(50).d]")[0] == r[1]
    g.js("show('menu');openSettings();stTab='hak';stRender()"); g.wait(200)
    t = g.js("document.getElementById('stDbgT').textContent")
    assert '%25' in t and '%50' in t and '%100' in t, t
    g.js("document.getElementById('stDbg').click();stCancel()")      # İptal: kaydedilmez
    assert not g.js("!!save.set.dbg")
    g.js("openSettings();stTab='hak';stRender();document.getElementById('stDbg').click();stSave()")
    assert g.js("save.set.dbg===true")
    assert g.js("shotDist(0).t") < 1                                   # sıfır güçte anında biter (cep çekimine girmez)
    g.js(SETUP); g.js("show('game');resize()"); g.wait(200)
    assert g.js("!!document.getElementById('dbgDist')")
    g.js("""()=>{for(const b of balls)if(b!==cue){b.pot=true;b.x=b.y=-999;}cue.x=60;cue.y=TH/2;aim=0;power=25;shoot();for(let f=0;f<3000;f++)if(!stepFrame())break;}""")
    t = g.js("document.getElementById('dbgDist').textContent")
    assert 'Son vuruş %25' in t, t
    g.js("save.set.dbg=false;dbgHud()")
    assert not g.js("!!document.getElementById('dbgDist')")
    no_errors(g)
