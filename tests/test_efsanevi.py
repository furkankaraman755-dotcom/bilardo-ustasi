"""surum-97: Efsanevi koleksiyonu — Sakura Katana (şeffaf WebP + Canvas animasyon)."""
from conftest import no_errors


def test_koleksiyon_secim_kayit(game):
    g = game(); g.login(); g.js("show('menu')"); g.wait(300)
    c = g.js("(()=>{const c=ALL_CUES.find(x=>x.id==='lg_sakura');return c&&[c.cat,c.model,c.st.length,c.img,c.sfx,cueCat(c)]})()")
    assert c == ['efs', 'legend', 4, 'sakura', 'sakura', 'legend']
    assert g.js("cueById('lg_sakura').name") == 'Sakura Katana'
    assert g.js("save.cues.includes('lg_sakura')")  # İstakalarım'da hazır
    g.js("openCues()"); g.wait(200)
    g.js("document.querySelector('#cueTabs [data-c=efs]').click()"); g.wait(400)
    row = "#cueList .cr.sak"
    assert g.js(f"!!document.querySelector('{row}')")
    assert g.js(f"document.querySelector('{row} .ccat').textContent") == 'Efsanevi'
    assert g.js(f"document.querySelector('{row} .cst').textContent").replace(' ', '') == 'GüçHedefAlmaFalsoSüre'
    assert g.js(f"document.querySelector('{row} canvas.cqStd').classList.contains('fxCv')")  # canlı çizilir
    g.js(f"document.querySelector('{row} .ca button').click()"); g.wait(200)
    assert g.js(f"[save.cue,document.querySelector('{row} .ca button').textContent.includes('Kullanılıyor')]") == ['lg_sakura', True]
    # Alınanlar (İstakalarım) sekmesinde de var
    g.js("document.querySelector('#cueTabs [data-c=own]').click()"); g.wait(300)
    assert g.js(f"!!document.querySelector('{row}')")
    # koleksiyon kartı
    g.js("document.querySelector('#cueTabs [data-c=coll]').click()"); g.wait(300)
    assert 'Efsanevi' in g.js("document.querySelector('#cueList .cqColl').textContent")
    g.reload()
    assert g.js("save.cue") == 'lg_sakura'
    no_errors(g)


def test_gorsel_ve_masada_hiza(game):
    g = game(); g.login()
    g.page.wait_for_function("CUE_IMG.sakura.complete&&CUE_IMG.sakura.naturalWidth>0&&CUE_IMG.sakura_glow.naturalWidth>0")
    r = g.js("""(()=>{const im=CUE_IMG.sakura,c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;const q=c.getContext('2d');q.drawImage(im,0,0);
      const d=q.getImageData(0,0,c.width,c.height).data,A=(x,y)=>d[(y*c.width+x)*4+3],cy=c.height>>1;
      let tip=0;for(let x=c.width-1;x>=0;x--)if(A(x,cy)>200){tip=x;break;}
      let but=c.width;for(let x=0;x<c.width;x++)if(A(x,cy)>200){but=x;break;}
      return [c.width,c.height,A(0,0),A(c.width-1,0),A(0,c.height-1),tip,but]})()""")
    w, h, a1, a2, a3, tip, but = r
    assert (w, h) == (1024, 128)
    assert max(a1, a2, a3) <= 3           # koyu arka plan şeffaf (kayıplı sıkıştırma payı)
    assert tip >= w - 4 and but <= 4      # uç sağ kenarda, kabza sol kenarda, şaft dikey ortada
    # masada: seçilen ıstaka aktif ve uç, normal ıstakalarla aynı noktaya (beyaz topun temas noktası) gelir
    g.js("save.cue='lg_sakura';persist();startGame('solo',null,{kind:'practice',game:'practice',label:'Egzersiz'})"); g.wait(1200)
    assert g.js("cueOf(0).sfx") == 'sakura'
    tips = g.js("""(()=>{const out={};for(const id of ['basic','lg_sakura']){const C=cueEff(cueById(id));const k=document.createElement('canvas').getContext('2d');
       let first=null;const T=k.drawImage.bind(k);k.drawImage=function(...a){if(!first){const m=k.getTransform();first=[m.e,m.f];}return T(...a);};
       const S0=k.save.bind(k);drawCue(k,100,50,400,50,C,6);out[id]=first;}return out;})()""")
    # resimli ıstaka çizimi ucu (x1,y1)=(100,50) noktasına koyar
    assert tips['lg_sakura'] == [100, 50]
    no_errors(g)


def test_animasyon_hizli(game):
    g = game(); g.login()
    g.page.wait_for_function("CUE_IMG.sakura.naturalWidth>0&&CUE_IMG.sakura_glow.naturalWidth>0")
    ms = g.js("""(()=>{const c=document.createElement('canvas');c.width=900;c.height=400;const q=c.getContext('2d'),C=cueEff(cueById('lg_sakura'));
      for(let i=0;i<20;i++)drawCue(q,700,200,100,200,C,6);const t0=performance.now();for(let i=0;i<200;i++)drawCue(q,700,200,100,200,C,6);return (performance.now()-t0)/200;})()""")
    assert ms < 4, ms  # 60 FPS bütçesinin (16.7 ms) küçük bir kısmı
    no_errors(g)
