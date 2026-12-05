"""surum-89/90/92: bant yansıması — referans video ölçümü: çıkış açısı hiç dikleşmez, hafif çarpmada yatıklaşır (4 bant), nişan çizgisi gerçek motorla aynı (çoklu bant, falso, cep ağızları), ölçekten bağımsız."""
from conftest import no_errors

PREP = r"""
window._tb=(keep)=>{startGame('2p');for(const b of balls)if(b.id&&!(keep||[]).includes(b.id)){b.pot=true;b.x=-999;b.y=-999;}};
/* oyun döngüsünün aynısı: kare başına ns alt adım + sürtünme; beyazın her alt adımdaki konumu kaydedilir */
window._run=(stopFirst)=>{const tr=[[cue.x,cue.y]];let cush=[];for(let n=0;n<6000&&moving;n++){let vm=0;for(const b of balls)if(!b.pot)vm=Math.max(vm,Math.abs(b.vx)+Math.abs(b.vy));
  const ns=NSUB;for(let i=0;i<ns;i++){const c0=cue.cush||0,vb=[cue.vx,cue.vy];physStep(1/ns);
    tr.push([cue.x,cue.y]);if((cue.cush||0)>c0)cush.push({x:cue.x,y:cue.y,vin:vb,vout:[cue.vx,cue.vy]});
    if(stopFirst&&(firstHit!==null||cue.pot))return {tr,cush,first:firstHit,pot:cue.pot,pk:cue.pk};}
  if(!friction())break;}return {tr,cush,first:firstHit,pot:cue.pot,pk:cue.pk};};
0;"""

def test_bant_gelis_acisi_yansima_acisina_esit(game):
    g = game(); g.login(); g.js(PREP)
    r = g.js(r"""(()=>{const out=[];const D=Math.PI/180;
      const cases=[]; /* [bant, x, y, açı(derece, banda dik yönden), normal] */
      for(const a of [12,30,45]){cases.push(['ust',380,190,-90+a,[0,1]],['ust',380,190,-90-a,[0,1]],['alt',380,190,90+a,[0,-1]],['alt',380,190,90-a,[0,-1]]);}
      for(const a of [8,22,36]){cases.push(['sol',200,190,180+a,[1,0]],['sol',200,190,180-a,[1,0]],['sag',560,190,a,[-1,0]],['sag',560,190,-a,[-1,0]]);}
      for(const [nm,x,y,ang,n] of cases)for(const sy of [0,-1,1]){_tb();cue.x=x;cue.y=y;aim=aimDraw=ang*D;power=45;spinX=0;spinY=sy;cueElev=0;shoot();
        const res=_run(false),c=res.cush[0];if(!c){out.push({nm,ang,sy,err:'bant yok'});continue;}
        const vi=c.vin,vo=c.vout,li=Math.hypot(...vi),lo=Math.hypot(...vo);
        const gin=Math.acos(Math.abs(vi[0]*n[0]+vi[1]*n[1])/li)/D,gout=Math.acos(Math.abs(vo[0]*n[0]+vo[1]*n[1])/lo)/D;
        const tin=vi[0]*n[1]-vi[1]*n[0],tout=vo[0]*n[1]-vo[1]*n[0]; /* bant boyunca yön korunur */
        const dist=nm==='ust'?c.y:nm==='alt'?TH-c.y:nm==='sol'?c.x:TW-c.x; /* temas noktası: merkez banttan tam R uzakta */
        out.push({nm,ang,sy,gin,gout,same:Math.sign(tin)===Math.sign(tout),back:(vo[0]*n[0]+vo[1]*n[1])>0,dist,keep:lo/li});}
      return out;})()""")
    for c in r:
        assert 'err' not in c, c
        assert c['gout'] >= c['gin'] - 0.05, c                # surum-92: çıkış açısı dikleşmez (referans video: yavaş topta yatıklaşır)
        assert c['gout'] - c['gin'] < 30, c                   # ama abartılı değil
        assert c['same'] and c['back'], c                    # doğru yöne seker
        assert abs(c['dist'] - 11.75) < 0.05, c              # gerçek temas noktası
        assert 0.4 < c['keep'] <= 0.951, c                   # surum-92: hıza bağlı (referans video: yavaş 0.43 … sert 0.92), en çok 0.95
    no_errors(g)


def test_nisan_cizgisi_gercek_yolla_birebir(game):
    """Çoklu bant, falso, düşük/yüksek güç, cep ağızlarına yakın atışlar: çizginin her noktası beyazın gerçek yolunun üstünde."""
    g = game(seed=7); g.login(); g.js(PREP); g.js("cueById(save.cue).guc=10")  # surum-101: karşılaştırma V_BASE hızıyla (Güç 10)
    #
    r = g.js(r"""(()=>{const out=[];let s=12345;const rnd=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};
      const AM={bounce:3,extra:3000};const cases=[];
      for(let i=0;i<40;i++)cases.push({x:60+rnd()*640,y:40+rnd()*300,a:rnd()*6.283,pw:25+rnd()*75,sx:i%3?0:(rnd()*2-1),sy:i%2?0:(rnd()*2-1),keep:i%4===0?[1,5,9]:[]});
      /* videodaki durum: köşe ceplerinin yanındaki bant/çene bölgesine gelen atışlar ve orta cep ağzı */
      for(const [tx,ty] of [[15,TH-R],[30,TH-R],[TW-20,R],[TW-R,TH-28],[R,22],[TW/2+14,TH-R],[TW/2-30,R],[6,6]])for(const pw of [40,90])cases.push({x:TW*.55,y:TH*.45,a:Math.atan2(ty-TH*.45,tx-TW*.55),pw,sx:0,sy:0,keep:[]});
      for(const c of cases){_tb(c.keep);balls.filter(b=>c.keep.includes(b.id)).forEach((b,k)=>{b.x=120+k*230;b.y=80+k*110;});
        cue.x=c.x;cue.y=c.y;if(balls.some(b=>b!==cue&&!b.pot&&Math.hypot(b.x-cue.x,b.y-cue.y)<3*R))continue;
        aim=aimDraw=c.a;power=c.pw;spinX=c.sx;spinY=c.sy;cueElev=0;_aimC=null;
        const tp=aimTrace(Math.cos(c.a),Math.sin(c.a),AM),raw=simTrace(cue.x,cue.y,strikeState(pw2v(AIM_REF_PW)*cuePowF(cueRaw(turn)),c.a,c.sx,c.sy,0,cueOf(turn).spinK||1),{bounces:3,extra:3000,maxLen:4000,keep:true});
        power=AIM_REF_PW;shoot(); /* surum-100: çizgi güçten bağımsız (sabit %50); gerçek yolla %50 atışta birebir */const real=_run(true);
        const lim=raw.aidAt>=0?raw.aidAt:tp.pts.length-(tp.b?1:0);let worst=0;
        for(let i=0;i<lim;i++){let m=1e9;for(const q of real.tr)m=Math.min(m,Math.hypot(q[0]-tp.pts[i][0],q[1]-tp.pts[i][1]));worst=Math.max(worst,m);}
        out.push({c,worst,aid:raw.aidAt>=0,bn:tp.bn,realBn:real.cush.length,tb:tp.b?tp.b.id:null,first:real.first,tpk:tp.pk?POCKETS.indexOf(tp.pk):null,rpk:real.pot?real.pk:null});}
      return out;})()""")
    assert len(r) >= 40
    exact = 0
    for c in r:
        assert c['worst'] < 1e-3, c                     # çizgi noktası gerçek yoldan sapmıyor
        if not c['aid']:
            exact += 1
            if c['tb'] is not None:
                assert c['first'] == c['tb'], c         # aynı topa değer
            if c['tpk'] is not None:
                assert c['rpk'] == c['tpk'] and c['bn'] == c['realBn'], c   # aynı cebe girer
            if c['tb'] is None and c['tpk'] is None and c['bn'] <= 3:
                assert c['realBn'] >= c['bn'], c
    assert exact >= 15, exact   # surum-100: hepsi %50 güçle (eskiden 25–100), durup 'yardım' çizgisine geçen atış daha çok
    no_errors(g)


def test_cep_agzi_bant_sayilmaz_ve_cizgi_kopuk_degil(game):
    g = game(); g.login(); g.js(PREP)
    r = g.js(r"""(()=>{_tb();cue.x=TW*.5;cue.y=TH*.5;const out={};
      /* köşe cebine doğru: çizgi cepte biter, bant sayılmaz */
      const a=Math.atan2(-TH*.5+6,-TW*.5+6);aim=aimDraw=a;power=60;spinX=spinY=0;cueElev=0;_aimC=null;
      const tp=aimTrace(Math.cos(a),Math.sin(a),{bounce:2,extra:400});out.pk=tp.pk?POCKETS.indexOf(tp.pk):null;out.bn=tp.bn;
      shoot();const real=_run(true);out.realPk=real.pot?real.pk:null;_tb();cue.x=TW*.5;cue.y=TH*.5;
      /* hedef top çizgisi (rayWall) cep ağzında bitmez, cebin içine kadar gider */
      const w=rayWall(TW*.5,TH*.5,Math.cos(a),Math.sin(a));out.ray=[w.t,w.pk?POCKETS.indexOf(w.pk):null];
      const w2=rayWall(200,TH*.5,0,1);out.ray2=[+w2.t.toFixed(3),w2.ny];
      /* çok bantlı çizgi (3 yansıma + 4. bantta biter → bn=4): ardışık noktalar arasında boşluk yok, geri dönüş yok */
      const b=-0.3;aim=aimDraw=b;_aimC=null;const t2=aimTrace(Math.cos(b),Math.sin(b),{bounce:3,extra:2000});let gap=0,back=0;
      for(let i=1;i<t2.pts.length;i++){const d=Math.hypot(t2.pts[i][0]-t2.pts[i-1][0],t2.pts[i][1]-t2.pts[i-1][1]);gap=Math.max(gap,d);}
      for(let i=2;i<t2.pts.length;i++){const ax=t2.pts[i-1][0]-t2.pts[i-2][0],ay=t2.pts[i-1][1]-t2.pts[i-2][1],bx=t2.pts[i][0]-t2.pts[i-1][0],by=t2.pts[i][1]-t2.pts[i-1][1];
        const la=Math.hypot(ax,ay),lb=Math.hypot(bx,by);if(la>.5&&lb>.5&&(ax*bx+ay*by)/(la*lb)<-.999)back++;}
      out.multi={bn:t2.bn,gap,back,inside:t2.pts.every(p=>p[0]>=R-1e-6&&p[0]<=TW-R+1e-6&&p[1]>=R-1e-6&&p[1]<=TH-R+1e-6)};
      return out;})()""")
    assert r['pk'] == 0 and r['bn'] == 0, r
    assert r['realPk'] == 0, r
    assert r['ray'][1] == 0, r
    assert abs(r['ray2'][0] - (190 - 11.75)) < 1e-3 and r['ray2'][1] == -1, r
    assert r['multi']['bn'] == 4 and r['multi']['back'] == 0 and r['multi']['inside'], r
    no_errors(g)


def test_nisan_hesabi_ekran_olcusunden_bagimsiz(game):
    res = []
    for w, h in ((915, 412), (640, 300), (1280, 720)):
        g = game(w=w, h=h); g.login(); g.js(PREP)
        res.append(g.js(r"""(()=>{_tb([1,2]);balls.filter(b=>b.id===1||b.id===2).forEach((b,k)=>{b.x=500+k*80;b.y=120+k*150;});cue.x=200;cue.y=250;
          aim=aimDraw=-.35;power=0;spinX=spinY=0;cueElev=0;_aimC=null;const tp=aimTrace(Math.cos(aim),Math.sin(aim),{bounce:2,extra:300});
          drawAim();return JSON.stringify(tp.pts.map(p=>p.map(v=>+v.toFixed(6))));})()"""))
        no_errors(g)
    assert res[0] == res[1] == res[2]


def test_onbellek_yeni_oyunda_eski_topu_dondurmez_ve_bant_ici(game):
    """Denetçi bulgusu: aynı konumlu yeni dizilimde önbellek eski top nesnesini döndürmesin; bant şeridinde başlayan çizgi banda girmesin."""
    g = game(); g.login()
    r = g.js(r"""(()=>{const AM={bounce:1,extra:90};startGame('2p');cue.x=TW*.25;cue.y=TH/2;aim=aimDraw=0;power=0;spinX=spinY=0;cueElev=0;aimTrace(1,0,AM);
      startGame('2p');cue.x=TW*.25;cue.y=TH/2;aim=aimDraw=0;const tp=aimTrace(1,0,AM);
      const w=rayWall(340,7.75,.6,-.8);return [!!tp.b&&balls.includes(tp.b),+w.t.toFixed(4)];})()""")
    assert r == [True, 0], r
    no_errors(g)
