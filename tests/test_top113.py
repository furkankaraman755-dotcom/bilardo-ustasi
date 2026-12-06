"""surum-113 (TOP113): yeni top görünümü — Furkan'ın referans görseli. Toplar kodla çizilir, renk/şerit/numara/noktalar 3B döner,
ışık/yansıma katmanı ekrana sabit ve önbellekli; boyut fizikteki R ile aynı; eski görünüm topGorunum('eski') ile geri gelir."""
from conftest import no_errors

HEX = {1: '#F7B500', 2: '#0B3FD0', 3: '#E00A14', 4: '#5E12B0', 5: '#FF5A00', 6: '#0C9A3A', 7: '#8A0A14', 8: '#0A0A0A'}

PIX = r"""(a)=>{const [id,rolls,S]=a;const b={id,M:[1,0,0,0,1,0,0,0,1],rv:0};
  for(const r of rolls)rollBall(b,r[0],r[1]);
  return Array.from(ballTex(b,S).getContext('2d').getImageData(0,0,S,S).data);}"""


def test_renk_tablosu_ve_doygun_renk(game):
    g = game(); g.login()
    col = g.js("COL113")
    assert {int(k): v.upper() for k, v in col.items()} == HEX
    r = g.js(r"""()=>{const S=160,L=lightLUT113(S),K=new Int32Array(S*S).fill(-1);for(let k=0;k<L.n;k++)K[L.ix[k]]=k;const out={};
      for(const id of [1,2,3,4,5,6,7,9,14]){const d=ballTex({id,M:[1,0,0,0,1,0,0,0,1],rv:0},S).getContext('2d').getImageData(0,0,S,S).data;
        const p=(28*S+28),k=K[p],base=hexRgb(COL113[id>8?id-8:id]);   /* sol üstte şeritten/numaradan uzak, yansıma dışı nokta yerine: ışık katmanıyla beklenen */
        const q=(80*S+30),kq=K[q];out[id]={got:Array.from(d.slice(q*4,q*4+3)),want:[0,1,2].map(c=>Math.min(255,Math.round(base[c]*L.mul[kq]+L.ad[kq*3+c])))};}
      return out;}""")
    for id_, v in r.items():
        assert all(abs(a - b) <= 2 for a, b in zip(v['got'], v['want'])), (id_, v)
        mx, mn = max(v['got']), min(v['got'])
        assert mx - mn > 120, (id_, v)                                 # çok doygun: kenara yakın da renk kaybolmaz
    no_errors(g)


def test_numara_dairesi_ve_serit_olculeri(game):
    g = game(); g.login()
    S = 160
    d = g.js(PIX, [13, [], S])
    px = lambda x, y: d[(y * S + x) * 4:(y * S + x) * 4 + 3]
    white = lambda p: min(p) > 170 and max(p) - min(p) < 40
    colored = lambda p: max(p) - min(p) > 80
    row = [white(px(x, 80)) or max(px(x, 80)) < 60 for x in range(S)]          # orta satır: beyaz daire + siyah rakam
    xs = [x for x in range(30, 130) if row[x]]
    circ = (max(xs) - min(xs) + 1) / S
    assert 0.42 <= circ <= 0.48, circ                                            # numara dairesi çapın %45'i
    col = [colored(px(32, y)) for y in range(S)]                                 # u=-0,6 sütunu: renkli şerit |v|<0,55
    band = sum(col) / S
    assert 0.52 <= band <= 0.58, band                                            # şerit %55
    pole = lambda p: min(p) > 120 and max(p) - min(p) < 50                   # gölgede/çuha yansımasında da beyaz (renksiz)
    assert pole(px(32, 20)) and pole(px(32, 140)), (px(32, 20), px(32, 140))  # üst-alt beyaz kutuplar
    no_errors(g)


def test_rakam_siyah_serif_ve_6_9_alti_cizgili(game):
    g = game(); g.login()
    r = g.js(r"""()=>{const f=id=>{const a=glyph113(id);let y1=0,x0=999,x1=0;for(let y=0;y<128;y++)for(let x=0;x<128;x++)if(a[y*128+x]>128){y1=Math.max(y1,y);x0=Math.min(x0,x);x1=Math.max(x1,x);}
        let run=0;for(let y=y1-3;y<=y1;y++){let c=0;for(let x=0;x<128;x++){c=a[y*128+x]>128?c+1:0;run=Math.max(run,c);}}return {run:run/(x1-x0+1)};};  /* en alttaki satırlarda kesintisiz yatay çizgi oranı */
      const d=ballTex({id:8,M:[1,0,0,0,1,0,0,0,1],rv:0},160).getContext('2d').getImageData(0,0,160,160).data;let dark=0;
      for(let y=60;y<100;y++)for(let x=60;x<100;x++){const i=(y*160+x)*4;if(d[i]<40&&d[i+1]<40&&d[i+2]<40)dark++;}
      return {g6:f(6),g8:f(8),g9:f(9),dark};}""")
    assert r['dark'] > 150, r                                   # rakam siyah
    # altı çizgi: 6 ve 9'un en alt satırları rakam genişliğine yakın düz çizgi; 8'in altı yuvarlak
    assert r['g6']['run'] > 0.7 and r['g9']['run'] > 0.7 and r['g8']['run'] < 0.85, r
    no_errors(g)


def test_rakam_hic_ayna_gorunmez(game):
    """Hangi yöne yuvarlanırsa yuvarlansın arka yüzdeki numara öne geldiğinde döndürülmüş görünür, aynalanmış görünmez."""
    g = game(); g.login()
    R = g.js("R")
    r = g.js(r"""(R)=>{const S=120,c0=S/2,rad=S*.2;
      const mask=rolls=>{const b={id:7,M:[1,0,0,0,1,0,0,0,1],rv:0};for(const q of rolls)rollBall(b,q[0],q[1]);
        const d=ballTex(b,S).getContext('2d').getImageData(0,0,S,S).data,m=[];for(let y=0;y<S;y++)for(let x=0;x<S;x++){const i=(y*S+x)*4;if(Math.hypot(x-c0,y-c0)<rad&&d[i]<90)m.push([x-c0,y-c0]);}return m;};
      const base=mask([]),set=new Set(base.map(p=>p[0]+','+p[1]));
      const score=(m,mir)=>{let best=0;for(let a=0;a<360;a+=4){const t=a*Math.PI/180,c=Math.cos(t),s=Math.sin(t);let h=0;
        for(const [x,y] of m){const xx=mir?-x:x,rx=Math.round(c*xx-s*y),ry=Math.round(s*xx+c*y);if(set.has(rx+','+ry))h++;}best=Math.max(best,h/m.length);}return best;};
      const out=[];for(let th=0;th<360;th+=45){const t=th*Math.PI/180,m=mask([[Math.PI*R*Math.cos(t),Math.PI*R*Math.sin(t)]]);out.push([th,score(m,false),score(m,true)]);}
      return out;}""", R)
    for th, plain, mir in r:
        assert plain > 0.65 and plain > mir + 0.12, (th, plain, mir)
    no_errors(g)


def test_boyut_fizikteki_R_ile_ayni_ve_isik_onbellekli(game):
    g = game(); g.login()
    r = g.js(r"""()=>{const c=document.createElement('canvas');c.width=c.height=200;const x=c.getContext('2d');const o=ctx;ctx=x;
      x.translate(100,100);x.scale(6,6);drawBall({id:5,x:-RAIL,y:-RAIL,noShadow:1});ctx=o;
      const d=x.getImageData(0,0,200,200).data;let x0=999,x1=-1;for(let px=0;px<200;px++){const i=(100*200+px)*4;if(d[i+3]>128){x0=Math.min(x0,px);x1=Math.max(x1,px);}}
      const a=lightLUT113(66),b=lightLUT113(66);setFeltRGB([1,2,3]);const c2=lightLUT113(66);
      return {w:x1-x0+1,want:2*R*6,same:a===b,changed:a!==c2};}""")
    assert abs(r['w'] - r['want']) <= 2, r                     # çizim çapı = 2R (fizik boyutu)
    assert r['same'] and r['changed'], r                       # ışık katmanı bir kez üretilir; masa rengi değişince yenilenir
    no_errors(g)


def test_eski_gorunume_donulebilir(game):
    g = game(); g.login()
    r = g.js(r"""()=>{const side=()=>{const d=ballTex({id:0,M:[1,0,0,0,1,0,0,0,1],rv:0},160).getContext('2d').getImageData(108,92,1,1).data;return Array.from(d);};
      const yeni=side();const m1=topGorunum('eski');const eski=side();const m2=topGorunum('yeni');const yeni2=side();return {yeni,eski,yeni2,m1,m2};}""")
    assert r['m1'] == 'eski' and r['m2'] == 'yeni', r
    assert r['eski'][0] - r['eski'][2] >= 12, r               # eski: fildişi
    assert abs(r['yeni'][0] - r['yeni'][2]) <= 8 and r['yeni'] == r['yeni2'], r
    no_errors(g)


def test_hareketli_16_top_cizimi_hizli(game):
    """16 top her karede dönerken doku üretimi hızlı kalır (önbellekli ışık; eski çizimden yavaş değil)."""
    g = game(); g.login()
    r = g.js(r"""()=>{const run=()=>{const bs=[];for(let i=0;i<16;i++)bs.push({id:i,M:[1,0,0,0,1,0,0,0,1],rv:0});for(const b of bs)ballTex(b,66);
        const t0=performance.now();let n=0;while(performance.now()-t0<400){for(const b of bs){rollBall(b,.7,.3);ballTex(b,66);}n++;}return (performance.now()-t0)/n;};
      topGorunum('eski');const e=run();topGorunum('yeni');const y=run();return {e,y};}""")
    assert r['y'] <= r['e'] * 1.15, r
    no_errors(g)


def test_sag_kenar_parlak_cizgisi_sagda(game):
    """Denetçi 113: 360°'yi aşan açı aralığı (320°→8°) sağ kenarda çizilir (önce merkez yanlış hesaplanıp sol alta düşüyordu)."""
    g = game(); g.login()
    r = g.js(r"""()=>{const S=160,L=lightLUT113(S),K=new Int32Array(S*S).fill(-1);for(let k=0;k<L.n;k++)K[L.ix[k]]=k;
      const at=(deg,s)=>{const t=deg*Math.PI/180,x=Math.floor(80+s*80*Math.cos(t)),y=Math.floor(80+s*80*Math.sin(t)),k=K[y*S+x];return L.ad[k*3];};
      return {sag:at(0,.885),sagUst:at(345,.885),solAlt:at(120,.885)};}""")
    assert r['sag'] > 120 and r['sagUst'] > 120, r       # sağ kenarda parlak çizgi var
    assert r['solAlt'] < 60, r                           # sol altta (çuha yansıması dışında) yanlış çizgi yok
    no_errors(g)
