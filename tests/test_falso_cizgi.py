"""surum-105: beyazın çarpma sonrası yolu falsoya göre — oyunun fizik motoruyla ön-simülasyon (postTrace).
surum-108'den beri bu yol ÇİZİLMİYOR (sapma çizgisi düz 90° kısa parça, test_sapma_kisa); aimPost() ile motorun doğruluğu burada korunur.
Takip ileri, geri çekme geri, durdurmada tam vuruşta ~0; bantta kırılır; boy AIM_LEN (2…4 çap); gerçek atış çizgiden gider."""
from conftest import no_errors

D = 2 * 11.75
SET = r'''(o)=>{startGame('2p',null,{kind:'2p',game:'8'});const C=cueById(save.cue);C.nisan=o.n;
 for(const b of balls)if(b.id&&b.id!==3){b.pot=true;b.x=-999;b.y=-999;}const t=balls.find(b=>b.id===3);t.x=o.tx;t.y=o.ty;cue.x=o.cx;cue.y=o.cy;
 turn=0;ballInHand=false;moving=false;over=false;spinX=0;spinY=0;cueElev=0;_aimC=null;_cgC=null;
 aim=aimDraw=Math.atan2(t.y+(o.off||0)*R-cue.y,t.x-cue.x);return 1;}'''
POST = r'''(o)=>{spinX=o.sx||0;spinY=o.sy||0;cueElev=o.el||0;const tp=aimPost();
 const p=tp.post||[];let len=0;for(let i=1;i<p.length;i++)len+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);
 const t=balls.find(b=>b.id===3),nx=(t.x-tp.gx)/(2*R),ny=(t.y-tp.gy)/(2*R),e=p.length?p[p.length-1]:[tp.gx,tp.gy];
 return {len,n:p.length,e,g:[tp.gx,tp.gy],nx,ny,ax:Math.cos(aimDraw),ay:Math.sin(aimDraw),L:aimL(cueById(save.cue)),cush:tp.post?0:0};}'''


def test_sabitler(game):
    g = game(); g.login()
    r = g.js("()=>[AIM_LEN_MIN,AIM_LEN_MAX,aimL({nisan:0,st:[0,0,0,0],cat:'std'})/(2*R),aimL({nisan:10,st:[0,0,0,0],cat:'std'})/(2*R),typeof postTrace,typeof bbImpulse]")
    assert r == [2, 4, 2, 4, 'function', 'function'], r
    no_errors(g)


def test_falso_cizgiyi_belirgin_degistirir(game):
    """Aynı nişanda Durdurma → Takip → Geri çekme: sapma çizgisi her seferinde belirgin değişir."""
    g = game(); g.login()
    for n in (0, 10):
        for off in (0, .3, .6):
            g.js(SET, {'n': n, 'tx': 420, 'ty': 190, 'cx': 420 - 4 * D, 'cy': 190, 'off': off})
            st = g.js(POST, {'sy': 0})
            fo = g.js(POST, {'sy': -1})   # üst falso = takip
            dr = g.js(POST, {'sy': 1})    # alt falso = geri çekme
            def along(c):  # çarpma noktasından geliş yönünde ne kadar ilerledi (+ ileri, − geri)
                return (c['e'][0] - c['g'][0]) * c['ax'] + (c['e'][1] - c['g'][1]) * c['ay']
            if off == 0:
                assert st['len'] <= fo['len'] + 0.05 and along(st) >= 0, (st, fo)  # surum-112: ortadan vuruş 4 çapta yuvarlanmaya geçmiş (referans gibi) → stop değil hafif takip; boy L ile sınırlı
            gap = lambda a, b: ((a['e'][0] - b['e'][0]) ** 2 + (a['e'][1] - b['e'][1]) ** 2) ** .5
            if off < .5:
                cap = st['len'] >= st['L'] - 0.5  # surum-112: durdurma da yuvarlanıp L boyuna ulaşabilir → takiple aynı çizgi
                assert (gap(fo, st) > 0.4 * D or cap) and gap(dr, st) > 0.4 * D and gap(fo, dr) > D, (fo, st, dr)  # belirgin fark (surum-110: tam güç 3,0 masa boyu/sn → %50 referans hız daha yüksek, top çizgi boyunca daha uzun kayar; 0,5 → 0,4 çap. aimPost surum-108'den beri çizilmiyor)
            else:  # orta kesmede motor dönüşü yavaş büker (Coulomb sürtünmesi): fark küçük ama yön doğru
                assert gap(fo, st) > 1 and gap(dr, st) > 0.5 * D, (fo, st, dr)
            assert (along(fo) > along(st) + 1 or st['len'] >= st['L'] - 0.5) and along(dr) < along(st) - 1, (fo, st, dr)  # takip ileri, geri çekme geri
            if off == 0:
                assert along(dr) < along(st) - 0.5 * D and along(fo) > 0.5 * D, (fo, dr)  # surum-112: Başlangıç ıstakası %50'de 4 çapta geri çekme ≈ stop + biraz (falso kaymayla söner)
            for c in (fo, dr):
                assert c['len'] <= c['L'] + 0.05, c                  # boy en çok AIM_LEN (bant yoksa)
                assert abs(c['len'] - c['L']) < 0.5 or c['len'] < c['L'], c
            if off >= .6:
                assert st['n'] > 3 and st['len'] > 0.5 * D, st       # kesme vuruşunda durdurmada da beyaz yana gider
    no_errors(g)


def test_cizgi_egri_ve_panelde_aninda(game):
    """Takip/geri çekmede çizgi eğri (simülasyon noktaları); falso değişince önbellek anında yenilenir."""
    g = game(); g.login()
    g.js(SET, {'n': 10, 'tx': 420, 'ty': 190, 'cx': 420 - 4 * D, 'cy': 190, 'off': .7})
    r = g.js(r"""()=>{const out=[];for(const sy of [-1,1]){spinY=sy;const p=aimPost().post;
      const a=p[0],b=p[p.length-1],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);let mx=0;
      for(const q of p)mx=Math.max(mx,Math.abs((q[0]-a[0])*dy-(q[1]-a[1])*dx)/l);out.push({n:p.length,mx});}
      spinY=0;const p0=aimPost().post;spinY=-1;const p1=aimPost().post;
      return {out,diff:Math.hypot(p0[p0.length-1][0]-p1[p1.length-1][0],p0[p0.length-1][1]-p1[p1.length-1][1])};}""")
    for c in r['out']:
        assert c['n'] >= 8 and c['mx'] > 0.3, r                       # düz değil, eğri (surum-112: kayma kısa → kavis kısa, referanstaki gibi neredeyse düz)
    assert r['diff'] > 0.2 * D, r   # surum-112: ince kesmede takip farkı küçük (kayma kısa); önbellek yine anında yenilenir
    no_errors(g)


def test_gercek_atis_cizgiden_gider(game):
    """Vur: beyaz top çarpmadan sonra çizgideki yoldan gider (referans güç %50, nişan çizgisinin gücü)."""
    g = game(); g.login()
    for n, off, sy, sx in ((0, 0, -1, 0), (0, 0, 1, 0), (10, .5, 0, 0), (10, .5, -1, 0), (10, .8, 1, 0), (5, -.4, .6, .5)):
        g.js(SET, {'n': n, 'tx': 420, 'ty': 190, 'cx': 420 - 4 * D, 'cy': 190 + 10, 'off': off})
        r = g.js(r"""(o)=>{spinX=o.sx;spinY=o.sy;const tp=aimPost(),p=tp.post;
          aim=aimDraw;power=AIM_REF_PW;shoot();let hit=false,path=[],len=0,px=0,py=0;
          for(let f=0;f<1500;f++){const mv=stepFrame();if(!hit&&firstHit!==null){hit=true;px=cue.x;py=cue.y;}
            else if(hit&&!cue.pot){len+=Math.hypot(cue.x-px,cue.y-py);px=cue.x;py=cue.y;if(len>aimL(cueById(save.cue)))break;path.push([cue.x,cue.y]);}if(!mv)break;}
          const dseg=(q,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l2=dx*dx+dy*dy;let t=l2?((q[0]-a[0])*dx+(q[1]-a[1])*dy)/l2:0;t=Math.max(0,Math.min(1,t));return Math.hypot(q[0]-a[0]-t*dx,q[1]-a[1]-t*dy);};
          let mx=0;for(const q of path){let m=1e9;for(let i=1;i<p.length;i++)m=Math.min(m,dseg(q,p[i-1],p[i]));if(p.length===1)m=Math.hypot(q[0]-p[0][0],q[1]-p[0][1]);mx=Math.max(mx,m);}
          return {mx,np:path.length,pl:p.length};}""", {'sx': sx, 'sy': sy})
        assert r['mx'] < 1.0, (n, off, sy, r)                             # çizgi = gerçek yol (1 birimden az; top yarıçapı 11,75)
    no_errors(g)


def test_bantta_kirilir_ve_kisa_parca(game):
    """Takipli vuruşta beyaz banda giderse çizgi bantta kırılır, kısa bir parça daha çizilir; yan falso o parçanın yönünü değiştirir."""
    g = game(); g.login()
    g.js(SET, {'n': 10, 'tx': 600, 'ty': 40, 'cx': 600 - 3 * D, 'cy': 40 + 2.2 * D, 'off': 0})
    r = g.js(r"""()=>{const out=[];for(const sx of [-.8,0,.8]){spinX=sx;spinY=-1;const tp=aimPost(),p=tp.post;
      let mi=0;for(let i=0;i<p.length;i++)if(p[i][1]<p[mi][1])mi=i;const e=p[p.length-1];
      let after=0;for(let i=mi+1;i<p.length;i++)after+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);
      out.push({miny:p[mi][1],after,ex:e[0]-p[mi][0],ey:e[1]-p[mi][1]});}spinX=spinY=0;return out;}""")
    for c in r:
        assert c['miny'] < 11.75 + 2 and c['after'] >= 0.8 * D - 0.5 and c['ey'] > 0, r   # bantta kırılır, geri döner
    assert abs(r[0]['ex'] - r[2]['ex']) > 1 and (r[0]['ex'] - r[1]['ex']) * (r[2]['ex'] - r[1]['ex']) < 0, r  # sol/sağ falso bant sonrası yönü iki yana değiştirir
    no_errors(g)


def test_ai_ve_kalkik_istaka(game):
    """Kalkık ıstakada (kavisli yol) sapma çizgisi de çizilir; hata yok."""
    g = game(); g.login()
    g.js(SET, {'n': 5, 'tx': 420, 'ty': 190, 'cx': 420 - 5 * D, 'cy': 190, 'off': .3})
    r = g.js(r"""()=>{spinY=-1;spinX=.5;cueElev=30;aimStubLast=null;drawAim();const a=aimStubLast;cueElev=0;spinX=spinY=0;drawAim();return a?a.length:-1;}""")
    assert r == 2, r                                                    # surum-108: kalkık ıstakada da düz kısa sapma çizgisi
    no_errors(g)
