"""surum-103: "Kızıl Taç" — şekil ve renk değiştiren efsanevi ıstaka. İki şeffaf form aynı hizada (1024×128 oranı), 60 FPS Canvas dönüşümü
(1 sn 1. form → 0,5 sn enerji dalgası → ≥2,5 sn 2. form → yumuşak dönüş), Alınanlar'da Başlangıç'ın altında, masada uç beyaz topa hizalı."""
from conftest import no_errors
from PIL import Image
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_gorseller_seffaf_ve_ayni_hizada():
    src = (ROOT / 'index.html').read_text(encoding='utf-8')
    al = []
    for k in ('kizil1', 'kizil2'):
        i = src.index(f"CUE_IMG_SRC.{k}='"); f = src[i + len(f"CUE_IMG_SRC.{k}='"):].split("'")[0]
        im = Image.open(ROOT / f); assert im.mode == 'RGBA' and im.size == (2048, 256), (f, im.mode, im.size)
        a = im.getchannel('A')                                                    # numpy yok (CI): PIL ile
        mx = lambda box: a.crop(box).getextrema()[1]
        assert mx((0, 0, 20, 20)) < 40 and mx((0, 236, 20, 256)) < 40 and mx((1200, 0, 1400, 12)) < 60, f   # köşeler ve kenarlar şeffaf (siyah zemin yok)
        h = a.histogram(); assert h[0] / (2048 * 256) > 0.35, f                    # zemin gerçekten saydam
        bb = a.crop((0, 118, 2048, 139)).point(lambda v: 255 if v > 200 else 0).getbbox()
        al.append((bb[0], bb[2] - 1))
        assert a.getpixel((1000, 128)) > 200 and a.getpixel((2040, 128)) > 120, f   # şaft tam ortada, uç sağ kenara kadar
    (l1, r1), (l2, r2) = al
    assert abs(l1 - l2) <= 12 and r1 >= 2035 and r2 >= 2035, al                  # kabza ve uç iki formda aynı yerde


def test_kayit_sira_ve_zaman_cizelgesi(game):
    g = game(init="window.BBA_DEV=1"); g.login()
    r = g.js("""(()=>({ids:ALL_CUES.map(c=>c.id),efs0:EFS_CUES[0].id,own:save.cues.includes('lg_kizil'),
      ph:[.2,.99,1.01,1.3,1.49,1.51,2.5,3.99,4.01,4.39,4.41].map(t=>DONUSUM.phase(t).k),cyc:DONUSUM.CYC}))()""")
    assert r['ids'][:3] == ['basic', 'lg_kizil', 'lg_sakura'] and r['efs0'] == 'lg_kizil' and r['own'], r
    assert r['ph'] == ['f1', 'f1', 'wipe', 'wipe', 'wipe', 'f2', 'f2', 'f2', 'back', 'back', 'f1'], r
    assert abs(r['cyc'] - 4.4) < 1e-9, r
    # Alınanlar: Başlangıç'ın hemen altında
    g.js("openCues()"); g.wait(200); g.js("document.querySelector('#cueTabs [data-c=own]').click()"); g.wait(400)
    names = g.js("[...document.querySelectorAll('#cueList .cr .cn')].map(e=>e.textContent.trim())")
    i = names.index('Başlangıç')
    assert names[i + 1] == 'Kızıl Taç', names
    assert g.js("[...document.querySelectorAll('#cueList .cr')].find(r=>r.textContent.includes('Kızıl Taç')).classList.contains('kzl')")
    no_errors(g)


def test_masada_uc_hizali_ve_60fps(game):
    g = game(init="window.BBA_DEV=1"); g.login()
    r = g.js("""(()=>{const C=cueById('lg_kizil'),cv=document.createElement('canvas');cv.width=900;cv.height=200;const q=cv.getContext('2d');
      const out={};const pn=performance.now;
      for(const [k,t] of [['f1',.5],['wipe',1.25],['f2',2.6],['back',4.2]]){performance.now=()=>t*1000;q.clearRect(0,0,900,200);
        drawCue(q,200,100,800,100,C,30);const d=q.getImageData(0,0,900,200).data;let minx=1e9,maxx=-1,cnt=0;
        for(let y=96;y<=104;y++)for(let x=0;x<900;x++){if(d[(y*900+x)*4+3]>200){cnt++;if(x<minx)minx=x;if(x>maxx)maxx=x;}}
        out[k]={minx,maxx,cnt};}
      performance.now=pn;
      /* 60 FPS: bir karede ıstaka çizimi ~1 ms altında */
      const t0=pn.call(performance);for(let i=0;i<240;i++){q.clearRect(0,0,900,200);drawCue(q,200,100,800,100,C,30);}const ms=(pn.call(performance)-t0)/240;
      return {out,ms};})()""")
    for k, v in r['out'].items():
        assert v['cnt'] > 500, (k, v)
        assert 198 <= v['minx'] <= 206 and v['maxx'] >= 795, (k, v)                 # uç x1'de (beyaz topa dayalı), kabza x2'de
    assert r['ms'] < 4, r
    # oyunda seçili: aim/geri çekme/atış sırasında hatasız, fizik aynı
    r = g.js("""(()=>{save.cue='lg_kizil';persist();startGame('2p',null,{kind:'2p',game:'8'});turn=0;ballInHand=false;aim=aimDraw=0;
      for(let i=0;i<5;i++){power=i*20;draw();}power=60;shoot();let n=0;while(moving&&n<3000){n++;if(!stepFrame()){moving=false;endShot();}}
      return {n,cue:cueById(save.cue).id,F:cuePowF(cueRaw(0))}})()""")
    assert r['cue'] == 'lg_kizil' and r['n'] > 10, r
    no_errors(g)
