"""surum-101: çizgi boyları ve en yüksek atış hızı ıstakanın Nişan/Güç (0–10) değerine bağlı.
L = AIM_LEN_MIN + (AIM_LEN_MAX-AIM_LEN_MIN)·Nişan/10 (top çapı; surum-105: 2…4) · hedef çizgisi = L·cos(θ) · beyaz sapma = motorun ön-simülasyonu, en çok L (surum-105, test_falso_cizgi)
· beyaz ilk çizgisi sınırsız (surum-102: ilk topa/banda kadar, halka ucunda, sekme yok) · HASSAS boyu değiştirmez · hız = V_BASE·(0.85+0.15·Güç/10)."""
from conftest import no_errors

D = 2 * 11.75

SET = r'''(o)=>{startGame('2p',null,{kind:'2p',game:'8'});const C=cueById(save.cue);C.nisan=o.n;C.guc=o.g;
 for(const b of balls)if(b.id&&b.id!==3){b.pot=true;b.x=-999;}const t=balls.find(b=>b.id===3);t.x=TW*.5;t.y=TH*.5;cue.x=t.x-o.dist;cue.y=TH*.5;
 turn=0;ballInHand=false;moving=false;over=false;spinX=0;spinY=0;cueElev=0;return 1;}'''


def test_sabitler_ve_formuller(game):
    g = game(); g.login()
    r = g.js("""()=>({k:[AIM_LEN_MIN,AIM_LEN_MAX,DEFLECT_SCALE,POWER_BONUS_MAX,typeof CUE_LINE_MIN,typeof cueLineL],
      bas:[cueNisan(cueById('basic')),cueGuc(cueById('basic'))],
      L:[0,5,10].map(n=>{const c={nisan:n,guc:0,st:[0,0,0,0],cat:'std'};return aimL(c)/(2*R);}),
      L13:aimL({st:[13,13,0,0],cat:'std'})/(2*R)})""")
    assert r['k'] == [2, 4, 0.65, 0.15, 'undefined', 'undefined'], r   # surum-102: CUE_LINE sınırı kaldırıldı
    assert r['bas'] == [0, 0], r                                           # Başlangıç: Nişan 0, Güç 0
    assert all(abs(a - b) < 1e-9 for a, b in zip(r['L'], [2, 3, 4])), r
    assert abs(r['L13'] - 4) < 1e-9, r                                     # en yüksek statü = Nişan 10, 4 çaptan uzun olmaz
    no_errors(g)


def test_hedef_ve_sapma_cizgisi(game):
    g = game(); g.login()
    for n in (0, 10):
        g.js(SET, {'n': n, 'g': 0, 'dist': 3 * D})
        r = g.js("""()=>{const t=balls.find(b=>b.id===3),out=[];
          for(const off of [0,.5,1,1.4]){const a=Math.atan2(t.y+off*R-cue.y,t.x-cue.x);aim=aimDraw=a;_aimC=null;
            const tp=aimTrace(Math.cos(a),Math.sin(a),AIM_FULL);if(!tp.b)continue;
            const nd=Math.hypot(t.x-tp.gx,t.y-tp.gy),nx=(t.x-tp.gx)/nd,ny=(t.y-tp.gy)/nd,vl=Math.hypot(tp.vx,tp.vy),c=Math.min(1,(tp.vx*nx+tp.vy*ny)/vl);
            const Lt=aimTargetLine(t,nx,ny,tp.vx/vl,tp.vy/vl),len=Math.hypot(Lt[1][0]-Lt[0][0],Lt[1][1]-Lt[0][1]);
            let pl=0;const p=tp.post||[];for(let i=1;i<p.length;i++)pl+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);out.push({off,len,c,pl,L:aimL(cueById(save.cue))});}return out;}""")
        assert len(r) == 4, r
        for c in r:
            assert abs(c['L'] - (2 + 2 * n / 10) * D) < 1e-9, c
            assert abs(c['len'] - c['L'] * c['c']) < 1e-6, c                 # L·cos(θ)
            assert c['pl'] == 0, c                                          # surum-108: motor yolu çizilmez/hesaplanmaz (sapma = düz 1,5 çap, test_sapma_kisa)
    no_errors(g)


REC = r'''()=>{const pn=performance.now;performance.now=()=>1000;const segs=[],rings=[];let cur=null;
 const o={moveTo:ctx.moveTo,lineTo:ctx.lineTo,arc:ctx.arc,stroke:ctx.stroke};
 ctx.moveTo=function(x,y){cur=[[x-RAIL,y-RAIL]];return o.moveTo.apply(this,arguments)};ctx.lineTo=function(x,y){cur&&cur.push([x-RAIL,y-RAIL]);return o.lineTo.apply(this,arguments)};
 ctx.arc=function(x,y,r){if(Math.abs(r-R)<1e-6)rings.push([x-RAIL,y-RAIL]);return o.arc.apply(this,arguments)};
 ctx.stroke=function(){if(cur&&cur.length>1&&ctx.strokeStyle==='#ffffff')segs.push(cur);return o.stroke.apply(this,arguments)};
 try{drawAim();}finally{Object.assign(ctx,o);performance.now=pn;}
 const m=segs[0],e=m[m.length-1];return {main:m,end:e,rings,start:m[0]};}'''


def test_ilk_cizgi_sinirsiz_halka_ucta(game):
    """surum-102: beyaz masanın ortasında. Boş yöne: çizgi ve halka bantta durur (sekme yok). Topa: çizgi o topa değer (hayalet top)."""
    g = game(); g.login()
    for n in (0, 10):
        g.js(SET, {'n': n, 'g': 0, 'dist': 8 * D})
        g.js("cue.x=TW/2;cue.y=TH/2;const t=balls.find(b=>b.id===3);t.x=TW/2+10*2*R;t.y=TH/2")
        # boş yönler (yukarı, aşağı, sol, çapraz): çizgi bantta biter, halka bantta, çizgi halkanın merkezinde
        for a in ('-1.2', '1.9', 'Math.PI', '-2.5', '2.2'):  # cep ağızlarından uzak boş yönler
            r = g.js(f"()=>{{aim=aimDraw={a};_aimC=null;return ({REC})()}}")
            ring = r['rings'][-1]
            bx, by = ring
            wall = g.js(f"(()=>{{const x={bx},y={by};return Math.min(x-R,TW-R-x,y-R,TH-R-y)}})()")
            assert abs(wall) < 1.5, (n, a, ring, wall)                                  # halka bantta
            gap = ((r['end'][0] - bx) ** 2 + (r['end'][1] - by) ** 2) ** .5
            assert abs(gap) < 0.6, (n, a, gap)                                         # surum-111: çizgi halkanın MERKEZİNE kadar (referans video 2)
            dx, dy = bx - g.js("cue.x"), by - g.js("cue.y"); L = (dx * dx + dy * dy) ** .5
            dev = max(abs((p[0] - g.js("cue.x")) * dy / L - (p[1] - g.js("cue.y")) * dx / L) for p in r['main'])
            assert dev < 0.6, (n, a, dev)                                               # tek doğru: sekme yok
            assert L > 8 * D or abs(wall) < 1.5                                         # uzunluk sınırı yok
        # topa nişan (10 çap uzakta): çizgi o topa değer
        r = g.js(f"()=>{{aim=aimDraw=0;_aimC=null;const o=({REC})();const t=balls.find(b=>b.id===3);return {{...o,tx:t.x,ty:t.y,b:(aimTrace(1,0,AIM_FULL).b||{{}}).id}}}}")
        ring = r['rings'][-1]
        assert r['b'] == 3, r
        assert abs(((ring[0] - r['tx']) ** 2 + (ring[1] - r['ty']) ** 2) ** .5 - 2 * 11.75) < 0.6, r   # hayalet top hedefe değiyor
        gap = ((r['end'][0] - ring[0]) ** 2 + (r['end'][1] - ring[1]) ** 2) ** .5
        assert abs(gap) < 0.6, gap   # surum-111: ana çizgi hayalet topun merkezine kadar
    no_errors(g)


def test_hassas_mod_boyu_degistirmez_ve_hiz(game):
    g = game(); g.login()
    g.js(SET, {'n': 7, 'g': 0, 'dist': 3 * D})
    r = g.js("""()=>{const pn=performance.now;performance.now=()=>1000;aim=aimDraw=.04;
      const rec=()=>{const L=[],o={};for(const k of ['moveTo','lineTo','arc']){o[k]=ctx[k];ctx[k]=function(...a){L.push(k+':'+a.slice(0,3).map(v=>(+v).toFixed(4)).join(','));return o[k].apply(this,a);};}
        try{drawAim();}finally{for(const k in o)ctx[k]=o[k];}return L.join(';');};
      save.set.prec=false;const a=rec();save.set.prec=true;const b=rec();save.set.prec=false;performance.now=pn;return a===b&&a.length>50;}""")
    assert r is True                                                           # HASSAS çizgiyi uzatmaz
    sp = {}
    for gg in (0, 5, 10):
        g.js(SET, {'n': 0, 'g': gg, 'dist': 8 * D})
        sp[gg] = g.js("()=>{aim=0;power=100;shots=1;shoot();const v=Math.hypot(cue.vx,cue.vy);moving=false;return v/MAXV}")
    assert abs(sp[0] - 0.85) < 1e-9 and abs(sp[5] - 0.925) < 1e-9 and abs(sp[10] - 1.0) < 1e-9, sp
    # surum-110: AÇILIŞ vuruşu (shots=0) en az BRK_MIN_F (şu an 0,85 = etkisiz); güçlü ıstakalar aynen
    br = {}
    BRK = g.js('BRK_MIN_F')
    for gg in (0, 5, 10):
        g.js(SET, {'n': 0, 'g': gg, 'dist': 8 * D})
        br[gg] = g.js("()=>{aim=0;power=100;shots=0;shoot();const v=Math.hypot(cue.vx,cue.vy);moving=false;return v/MAXV}")
    assert abs(br[0] - max(0.85, BRK)) < 1e-9 and abs(br[5] - max(0.925, BRK)) < 1e-9 and abs(br[10] - 1.0) < 1e-9, br
    no_errors(g)


def test_sifir_boy_nokta_yok_ve_10top_cep(game):
    """denetçi: 90°'ye yakın kesmede hedef çizgisi 0 boy → tek başına nokta (moveTo+çok kısa lineTo) çizilmez (surum-110: çoklu çizginin içindeki kısa son parça nokta değildir); 10 Top'ta (surum-110) cep artık otomatik seçilmez."""
    g = game(); g.login()
    g.js(SET, {'n': 0, 'g': 0, 'dist': 3 * D})
    r = g.js("""()=>{const t=balls.find(b=>b.id===3),pn=performance.now;performance.now=()=>1000;const a=Math.atan2(t.y+1.999*R-cue.y,t.x-cue.x);aim=aimDraw=a;_aimC=null;
      const L=[];const o=ctx.moveTo,l=ctx.lineTo;let last=null;ctx.moveTo=function(x,y){last=[x,y];return o.apply(this,arguments)};ctx.lineTo=function(x,y){if(last&&Math.hypot(x-last[0],y-last[1])<.5)L.push('nokta');last=null;return l.apply(this,arguments)};
      try{drawAim();}finally{ctx.moveTo=o;ctx.lineTo=l;performance.now=pn;}return L.length}""")
    assert r == 0, r
    r = g.js("""()=>{startGame('ai','easy',{kind:'match',room:TEN10_ROOM,game:'10',label:'t'});clearTimeout(aiTimer);turn=0;shots=3;ballInHand=false;moving=false;over=false;
      const t=balls.filter(b=>b.id&&!b.pot).sort((a,b)=>Math.hypot(b.x-cue.x,b.y-cue.y)-Math.hypot(a.x-cue.x,a.y-cue.y))[0];
      callPk=null;callManual=false;aim=aimDraw=Math.atan2(t.y-cue.y,t.x-cue.x);_aimC=null;drawAim();const far=Math.hypot(t.x-cue.x,t.y-cue.y)/(2*R);clearTimeout(aiTimer);return {pk:callPk,far}}""")
    assert r['far'] > 6 and r['pk'] is None, r      # surum-110 (Furkan): 10 Top'ta cep otomatik seçilmez, oyuncu cebe dokunur
    no_errors(g)


def test_cebe_giden_ve_banda_yapisik(game):
    """denetçi: yolda top yokken cebe giden çizgide halka cebin içine çizilmez; beyaz banda yapışıkken geri çizgi/nokta yok."""
    g = game(); g.login()
    g.js(SET, {'n': 0, 'g': 0, 'dist': 8 * D})
    r = g.js(f"""()=>{{const q=POCKETS.reduce((a,p)=>Math.abs(p.x-TW/2)+p.y<Math.abs(a.x-TW/2)+a.y?p:a);cue.x=q.x;cue.y=TH*.5;const t3=balls.find(b=>b.id===3);t3.pot=true;t3.x=-999;aim=aimDraw=Math.atan2(q.y-cue.y,q.x-cue.x);_aimC=null;
      const tp=aimTrace(Math.cos(aim),Math.sin(aim),AIM_FULL);const o=({REC})();return {{pk:tp.pk?POCKETS.indexOf(tp.pk):null,rings:o.rings.filter(p=>Math.hypot(p[0]-q.x,p[1]-q.y)<q.r+R).length}}}}""")
    assert r['pk'] is not None and r['pk'] >= 0 and r['rings'] == 0, r
    r = g.js("()=>{cue.x=TW*.4;cue.y=R+0.01;aim=aimDraw=-Math.PI/2;_aimC=null;const p=aimTrimEnd([[cue.x,cue.y-R],[cue.x,cue.y]]);let l=0;for(let i=1;i<p.length;i++)l+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return l}")
    assert r < 0.5, r   # lineIf çizmez: geri çizgi/nokta yok
    no_errors(g)
