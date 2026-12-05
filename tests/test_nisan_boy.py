"""surum-101: çizgi boyları ve en yüksek atış hızı ıstakanın Nişan/Güç (0–10) değerine bağlı.
L = AIM_LEN_MIN + (AIM_LEN_MAX-AIM_LEN_MIN)·Nişan/10 (top çapı) · hedef çizgisi = L·cos(θ) · beyaz sapma = DEFLECT_SCALE·L·sin(θ)
· beyaz ilk çizgisi = CUE_LINE_MIN…MAX (topa/banda değince durur, sekme yok) · HASSAS boyu değiştirmez · hız = V_BASE·(0.85+0.15·Güç/10)."""
from conftest import no_errors

D = 2 * 11.75

SET = r'''(o)=>{startGame('2p',null,{kind:'2p',game:'8'});const C=cueById(save.cue);C.nisan=o.n;C.guc=o.g;
 for(const b of balls)if(b.id&&b.id!==3){b.pot=true;b.x=-999;}const t=balls.find(b=>b.id===3);t.x=TW*.5;t.y=TH*.5;cue.x=t.x-o.dist;cue.y=TH*.5;
 turn=0;ballInHand=false;moving=false;over=false;spinX=0;spinY=0;cueElev=0;return 1;}'''


def test_sabitler_ve_formuller(game):
    g = game(); g.login()
    r = g.js("""()=>({k:[AIM_LEN_MIN,AIM_LEN_MAX,CUE_LINE_MIN,CUE_LINE_MAX,DEFLECT_SCALE,POWER_BONUS_MAX],
      bas:[cueNisan(cueById('basic')),cueGuc(cueById('basic'))],
      L:[0,5,10].map(n=>{const c={nisan:n,guc:0,st:[0,0,0,0],cat:'std'};return [aimL(c)/(2*R),(cueLineL(c)-R)/(2*R)];}),
      L13:aimL({st:[13,13,0,0],cat:'std'})/(2*R)})""")
    assert r['k'] == [1.2, 2.4, 3.5, 5.5, 0.65, 0.15], r
    assert r['bas'] == [0, 0], r                                           # Başlangıç: Nişan 0, Güç 0
    exp = [[1.2, 3.5], [1.8, 4.5], [2.4, 5.5]]
    assert all(abs(a - b) < 1e-9 for x, y in zip(r['L'], exp) for a, b in zip(x, y)), r
    assert abs(r['L13'] - 2.4) < 1e-9, r                                   # en yüksek statü = Nişan 10, 2,4 çaptan uzun olmaz
    no_errors(g)


def test_hedef_ve_sapma_cizgisi(game):
    g = game(); g.login()
    for n in (0, 10):
        g.js(SET, {'n': n, 'g': 0, 'dist': 3 * D})
        r = g.js("""()=>{const t=balls.find(b=>b.id===3),out=[];
          for(const off of [0,.5,1,1.4]){const a=Math.atan2(t.y+off*R-cue.y,t.x-cue.x);aim=aimDraw=a;_aimC=null;
            const tp=aimTrace(Math.cos(a),Math.sin(a),{bounce:0,extra:0,maxLen:cueLineL(cueById(save.cue))});if(!tp.b)continue;
            const nd=Math.hypot(t.x-tp.gx,t.y-tp.gy),nx=(t.x-tp.gx)/nd,ny=(t.y-tp.gy)/nd,vl=Math.hypot(tp.vx,tp.vy),c=Math.min(1,(tp.vx*nx+tp.vy*ny)/vl);
            const Lt=aimTargetLine(t,nx,ny,tp.vx/vl,tp.vy/vl),len=Math.hypot(Lt[1][0]-Lt[0][0],Lt[1][1]-Lt[0][1]);
            out.push({off,len,c,dl:deflectL(c),L:aimL(cueById(save.cue))});}return out;}""")
        assert len(r) == 4, r
        for c in r:
            s = (1 - c['c'] ** 2) ** .5
            assert abs(c['L'] - (1.2 + 1.2 * n / 10) * D) < 1e-9, c
            assert abs(c['len'] - c['L'] * c['c']) < 1e-6, c                 # L·cos(θ)
            assert abs(c['dl'] - 0.65 * c['L'] * s) < 1e-6, c                # 0,65·L·sin(θ)
    no_errors(g)


def test_ilk_cizgi_boyu_durur_sekmez(game):
    g = game(); g.login()
    out = {}
    for n in (0, 10):
        Lc = (3.5 + 2 * n / 10) * D
        # hedef uzakta (8 çap): çizgi Lc boyunda biter, topa ulaşmaz
        g.js(SET, {'n': n, 'g': 0, 'dist': 8 * D})
        far = g.js("""()=>{aim=aimDraw=0;_aimC=null;const tp=aimTrace(1,0,{bounce:0,extra:0,maxLen:cueLineL(cueById(save.cue))});
          let l=0;for(let i=1;i<tp.pts.length;i++)l+=Math.hypot(tp.pts[i][0]-tp.pts[i-1][0],tp.pts[i][1]-tp.pts[i-1][1]);return {b:!!tp.b,l}}""")
        assert not far['b'] and abs(far['l'] - (Lc + 11.75)) < 1.0, (n, far, Lc)   # merkezden Lc+R = görünen çizgi (kenardan) Lc
        # hedef yakında (2,5 çap): topa değince durur
        g.js(SET, {'n': n, 'g': 0, 'dist': 2.5 * D})
        near = g.js("()=>{aim=aimDraw=0;_aimC=null;const tp=aimTrace(1,0,{bounce:0,extra:0,maxLen:cueLineL(cueById(save.cue))});return {b:tp.b&&tp.b.id,gx:tp.gx-cue.x}}")
        assert near['b'] == 3 and abs(near['gx'] - (2.5 * D - D)) < 0.5, near
        # banda yakın: bantta durur, sekme yok (bütün noktalar tek doğru üzerinde)
        g.js(SET, {'n': n, 'g': 0, 'dist': 8 * D})
        wall = g.js("""()=>{cue.x=TW-2*2*R;cue.y=TH*.3;const a=-.5;aim=aimDraw=a;_aimC=null;const dx=Math.cos(a),dy=Math.sin(a);
          const tp=aimTrace(dx,dy,{bounce:0,extra:0,maxLen:cueLineL(cueById(save.cue))});let dev=0,l=0;
          for(const p of tp.pts){const ox=p[0]-cue.x,oy=p[1]-cue.y;dev=Math.max(dev,Math.abs(ox*dy-oy*dx));l=Math.max(l,Math.hypot(ox,oy));}return {dev,l,bn:tp.bn||0}}""")
        assert wall['dev'] < 0.5 and wall['l'] < Lc - 1, (n, wall)   # bantta biter, yansıma çizgisi yok
        out[n] = far['l']
    assert out[10] > out[0]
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
        sp[gg] = g.js("()=>{aim=0;power=100;shoot();const v=Math.hypot(cue.vx,cue.vy);moving=false;return v/MAXV}")
    assert abs(sp[0] - 0.85) < 1e-9 and abs(sp[5] - 0.925) < 1e-9 and abs(sp[10] - 1.0) < 1e-9, sp
    no_errors(g)


def test_sifir_boy_nokta_yok_ve_10top_cep(game):
    """denetçi: 90°'ye yakın kesmede hedef çizgisi 0 boy → nokta çizilmez; 10 Top'ta kısa çizgi topa ulaşmasa da otomatik cep seçilir."""
    g = game(); g.login()
    g.js(SET, {'n': 0, 'g': 0, 'dist': 3 * D})
    r = g.js("""()=>{const t=balls.find(b=>b.id===3),pn=performance.now;performance.now=()=>1000;const a=Math.atan2(t.y+1.999*R-cue.y,t.x-cue.x);aim=aimDraw=a;_aimC=null;
      const L=[];const o=ctx.moveTo,l=ctx.lineTo;let last=null;ctx.moveTo=function(x,y){last=[x,y];return o.apply(this,arguments)};ctx.lineTo=function(x,y){if(last&&Math.hypot(x-last[0],y-last[1])<.5)L.push('nokta');last=[x,y];return l.apply(this,arguments)};
      try{drawAim();}finally{ctx.moveTo=o;ctx.lineTo=l;performance.now=pn;}return L.length}""")
    assert r == 0, r
    r = g.js("""()=>{startGame('ai','easy',{kind:'match',room:TEN10_ROOM,game:'10',label:'t'});clearTimeout(aiTimer);turn=0;shots=3;ballInHand=false;moving=false;over=false;
      const t=balls.filter(b=>b.id&&!b.pot).sort((a,b)=>Math.hypot(b.x-cue.x,b.y-cue.y)-Math.hypot(a.x-cue.x,a.y-cue.y))[0];
      callPk=null;callManual=false;aim=aimDraw=Math.atan2(t.y-cue.y,t.x-cue.x);_aimC=null;drawAim();const far=Math.hypot(t.x-cue.x,t.y-cue.y)/(2*R);clearTimeout(aiTimer);return {pk:callPk,far}}""")
    assert r['far'] > 6 and r['pk'] is not None, r
    no_errors(g)
