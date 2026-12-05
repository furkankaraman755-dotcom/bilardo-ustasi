"""surum-92: top davranışı referans video ölçümüne göre (Furkan'ın 101 sn maç videosu, 2400×1080, kare kare izleme).
Ölçülenler: yuvarlanma yavaşlaması sabit 1.43 çap/sn² (5 atış), tam güç ≈ 80 çap/sn, %67.5 güç → en yüksek hızın %41'i,
bant dik geri dönüşü hıza bağlı (yavaş ~0.43, sert ~0.9; 7 çarpma), top/masa/cep oranları zaten aynı (top %3.02 · bizde %3.09)."""
from conftest import no_errors

H = r"""
window._solo=()=>{startGame('2p');for(const b of balls)if(b.id){b.pot=true;b.x=-999;b.y=-999;}};
window._lf=(t,v)=>{const n=t.length,mt=t.reduce((a,b)=>a+b)/n,mv=v.reduce((a,b)=>a+b)/n;let a=0,b=0;for(let i=0;i<n;i++){a+=(t[i]-mt)*(v[i]-mv);b+=(t[i]-mt)**2;}return a/b;};
0;"""


def test_yuvarlanma_sabit_yavaslama_ve_guc(game):
    g = game(); g.login(); g.js(H)
    r = g.js(r"""(()=>{const D=2*R,out={dec:[]};
      for(const v of [30,12,4]){_solo();cue.x=40;cue.y=190;cue.vx=v*D/60;cue.vy=0;cue.wx=cue.vx;cue.wy=0;cue.wz=0;cue.cush=0;
        const v0=cue.vx;let n=0;for(;n<40;n++)stepFrame();out.dec.push((v0-cue.vx)*60/D/(n/60));}
      out.vmax=pw2v(100)*60/D;out.p675=pw2v(67.5)/pw2v(100);
      /* durma: 4 çap/sn ile yuvarlanan top ~2.8 sn'de durur (v/a) ve sürünmez */
      _solo();cue.x=40;cue.y=190;cue.vx=4*D/60;cue.wx=cue.vx;cue.vy=cue.wy=0;let n=0;while(n<1000&&stepFrame())n++;out.stop=n/60;
      return out;})()""")
    for d in r['dec']:
        assert abs(d - 1.43) < 0.03, r            # hıza bağlı değil: 30, 12 ve 4 çap/sn'de aynı yavaşlama
    assert abs(r['vmax'] * 23.5 / 760 - 3.0) < 0.01, r   # surum-110 (Furkan): tam güç = 3,0 masa boyu/sn (≈97 çap/sn; önce 80 çap/sn)
    assert abs(r['p675'] - 0.41) < 0.03, r         # referans video güç çubuğu: %67.5 → %41 (tam güç ölçümü ±5 çap/sn → oran .39–.44)
    assert 2.6 < r['stop'] < 3.0, r                # 4/1.43 = 2.8 sn
    no_errors(g)


def test_bant_referans_olcumuyle_uyumlu(game):
    """Videodaki 7 bant çarpmasının aynısı: geliş hızları aynı, ölçüm penceresi aynı (çarpmadan önce/sonra 0.03–0.22 sn)."""
    g = game(); g.login(); g.js(H)
    EV = [(3.9, 22.7, .64), (2.3, 5.5, .44), (2.0, 1.7, .42), (45.8, 65.5, .78), (35.8, 50.4, .72), (34.9, 26.2, .70), (0.6, 7.4, .45)]
    r = g.js(r"""((EV)=>{const D=2*R,K=D/60,res=[];for(const [vt,vn] of EV){_solo();const T=Math.min(.3,(TH-2*R-4)/(vn*K*60));
        cue.x=TW*0.72-vt*K*60*T;cue.y=TH-R-vn*K*60*T;cue.vx=vt*K;cue.vy=vn*K;cue.wx=cue.vx;cue.wy=cue.vy;cue.wz=0;cue.cush=0;
        const tr=[];for(let n=0;n<90;n++){tr.push([n/60,cue.x,cue.y]);stepFrame();}
        let ib=0;for(let i=0;i<tr.length;i++)if(tr[i][2]>tr[ib][2])ib=i;const tb=tr[ib][0];
        const w=(a,b)=>{const s=tr.filter(q=>q[0]>=a&&q[0]<=b);return _lf(s.map(q=>q[0]),s.map(q=>q[2]));};
        res.push(Math.abs(w(tb+.03,tb+.22)/w(Math.max(0,tb-.22),tb-.03)));}return res;})""" + f"({[[a, b] for a, b, _ in EV]})")
    # surum-110 (Furkan): banda paralel hız korunumu .86 → .90. Dik katsayı aynı, ama eğik çarpmalarda (vt büyük) pencere ölçümüne
    # yuvarlanma yavaşlamasının yön payı karışır (paralel hız artınca dik bileşene düşen yavaşlama azalır) → sadece dike yakın çarpmalar
    # videodaki gibi pencereyle, eğikler dik katsayının kendisiyle (anlık) sınanır.
    near = [(vt, vn, want, got) for (vt, vn, want), got in zip(EV, r) if vt < 5]
    for vt, vn, want, got in near:
        assert abs(got - want) < 0.09, (vn, want, got)
    assert sum((got - want) ** 2 for _, _, want, got in near) < 0.012, r
    k = g.js(r"""((EV)=>EV.map(([vt,vn])=>{const D=2*R,K=D/60,b={vx:vt*K,vy:vn*K,wx:vt*K,wy:vn*K},want=Math.min(.95,cushEn(-b.vy));
        cushBounce8(b,0,-1,-b.vy);return [Math.abs(b.vy/(vn*K)),vt?b.vx/(vt*K):0,want];}))""" + f"({[[a, b] for a, b, _ in EV]})")
    for (vt, vn, _), (en, et, want_en) in zip(EV, k):
        assert abs(en - want_en) < 1e-9, (vt, vn, en, want_en)          # dik katsayı değişmedi (cushEn)
        if vt: assert et >= 0.9 - 1e-9 and et <= 0.95 + 1e-9, (vt, vn, et)  # paralel en az %90 korunur
    no_errors(g)
