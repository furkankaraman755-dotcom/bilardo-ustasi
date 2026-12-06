"""surum-110: yeni beyaz top; surum-113 (TOP113): parlak beyaz #F8F8F8, gövdeye sabit 6 siyah nokta (çap = top çapının %10'u), 3B yön matrisiyle döner,
kenarda perspektifle basık elips, arka yüz çizilmez; hayalet top aynı doku, yarı saydam. Bütün odalar ortak drawBall → ballTex."""
from conftest import no_errors

TEX = r"""(rots)=>{const S=160,b={id:0,x:0,y:0,M:[1,0,0,0,1,0,0,0,1],rv:0};
  for(const r of rots){if(r[0]==='roll')rollBall(b,r[1],r[2]);else{const l=Math.hypot(r[0],r[1],r[2]);rotBall(b,r[0]/l,r[1]/l,r[2]/l,r[3]);}}
  const d=ballTex(b,S).getContext('2d').getImageData(0,0,S,S).data,rr=S/2,LT=lightLUT113(S),K=new Int32Array(S*S).fill(-1);for(let k=0;k<LT.n;k++)K[LT.ix[k]]=k; /* nokta = aynı ışıkta beyazın yarısından koyu piksel */
  let n=0,sx=0,sy=0,x0=1e9,x1=-1,y0=1e9,y1=-1,inner=0;
  for(let y=0;y<S;y++)for(let x=0;x<S;x++){const i=(y*S+x)*4,u=(x+.5-rr)/rr,v=(y+.5-rr)/rr;if(u*u+v*v>.8||d[i+3]<250)continue;
    const k=K[y*S+x];if(k>=0&&d[i]<.5*Math.min(255,CB113[0]*LT.mul[k]+LT.ad[k*3])){n++;sx+=x;sy+=y;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y);}}
  const px=(x,y)=>Array.from(d.slice((y*S+x)*4,(y*S+x)*4+4));
  return {n,cx:n?sx/n-rr:0,cy:n?sy/n-rr:0,w:x1-x0+1,h:y1-y0+1,center:px(80,80),side:px(108,92)};}"""


def test_renk_ve_on_nokta(game):
    g = game(); g.login()
    r = g.js(TEX, [])
    assert max(r['center'][:3]) < 70, r                               # ön yüzdeki nokta siyah
    a = r['side']
    assert a[0] >= 185 and abs(a[0] - a[2]) <= 8, r                    # surum-113: parlak, nötr beyaz (#F8F8F8; fildişi değil)
    # tek nokta görünür (arka yüz çizilmez); alanı π·(0,10·80)² ≈ 201 piksel
    assert 160 <= r['n'] <= 250, r
    assert abs(r['cx']) < 1 and abs(r['cy']) < 1, r
    no_errors(g)


def test_perspektif_elips(game):
    """45° dönünce iki nokta yanlara kayar ve yatayda basık görünür (genişlik/yükseklik ≈ cos45)."""
    g = game(); g.login()
    r = g.js(TEX, [[0, 1, 0, 0.7853981]])
    assert 2 * 160 * 0.6 <= r['n'] <= 2 * 210, r                     # iki nokta, ikisi de küçülmüş
    one = g.js(TEX.replace("u*u+v*v>.8", "u*u+v*v>.8||u<0"), [[0, 1, 0, 0.7853981]])
    assert 0.55 <= one['w'] / one['h'] <= 0.85, one
    no_errors(g)


def test_alti_nokta_esit_aralik(game):
    """Gövde eksenleri: 90°'lik dönüşlerin hepsinde ön yüze yine tam bir nokta gelir (6 yön)."""
    g = game(); g.login()
    for rot in ([1, 0, 0, 1.5707963], [1, 0, 0, -1.5707963], [0, 1, 0, 1.5707963], [0, 1, 0, -1.5707963], [0, 1, 0, 3.1415926]):
        r = g.js(TEX, [rot])
        assert 160 <= r['n'] <= 250 and abs(r['cx']) < 1 and abs(r['cy']) < 1, (rot, r)
    no_errors(g)


def test_yuvarlanma_ve_falso_okunur(game):
    g = game(); g.login()
    R = g.js("R")
    # sağa yuvarlanma: öndeki nokta sağa gider
    r = g.js(TEX.replace("u*u+v*v>.8", "u*u+v*v>.8||u<-.5"), [['roll', R * 0.5, 0]])   # soldan gelen ikinci nokta sayılmaz
    assert r['cx'] > 20 and abs(r['cy']) < 2, r
    # aşağı yuvarlanma: nokta aşağı gider
    r = g.js(TEX.replace("u*u+v*v>.8", "u*u+v*v>.8||v<-.5"), [['roll', 0, R * 0.5]])
    assert r['cy'] > 20 and abs(r['cx']) < 2, r
    # yan falso (z ekseni): kenara kaymış nokta merkez etrafında döner
    # surum-113: sadece iç bölge (s<0,71) sayılır; kenardaki (s≈0,88) ikinci nokta sabit parlak kenar çizgisinin altında kalıp çıkabiliyor
    T5 = TEX.replace("u*u+v*v>.8", "u*u+v*v>.5")
    a = g.js(T5, [[0, 1, 0, 0.5]])
    b = g.js(T5, [[0, 1, 0, 0.5], [0, 0, 1, 0.6]])
    import math
    ang = math.atan2(b['cy'], b['cx']) - math.atan2(a['cy'], a['cx'])
    assert abs(ang - 0.6) < 0.08, (a, b)
    assert abs(math.hypot(a['cx'], a['cy']) - math.hypot(b['cx'], b['cy'])) < 1.5, (a, b)
    no_errors(g)


def test_hayalet_halka_ici_bos(game):
    """surum-111 (Furkan: referanstaki gibi): hayalet top içi boş ince halka; içi çuha, halka beyaz ve iki yanı koyu."""
    g = game(); g.login()
    r = g.js(r"""()=>{startGame('2p',null,{kind:'2p',game:'8'});const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
      x.fillStyle='rgb(20,60,140)';x.fillRect(0,0,W,H);const o=ctx;ctx=x;aimGhost(300,150);ctx=o;
      const p=(px,py)=>Array.from(x.getImageData(Math.round(px),Math.round(py),1,1).data);
      let mx=0;for(let k=-3;k<=3;k+=.25){const q=p(300+RAIL+R+k,150+RAIL);mx=Math.max(mx,q[0]);}
      return {in:p(300+RAIL-R*.45,150+RAIL+R*.1),out:p(300+RAIL+R*2.5,150+RAIL),ring:mx}}""")
    assert r['in'][:3] == [20, 60, 140] and r['out'][:3] == [20, 60, 140], r   # içi boş (yarı saydam top yok)
    assert r['ring'] > 200, r                                                     # halka beyaz
    no_errors(g)

