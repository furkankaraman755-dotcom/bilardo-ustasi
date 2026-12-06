"""surum-81 fizik: karesel güç eğrisi, gerçek falso (w dönüşü), bant 0.85, çoklu çarpışma, açılış dağılımı."""
from conftest import no_errors

SIM = r"""((cfg)=>{
 startGame('2p');cueById(save.cue).guc=10; /* surum-101: fizik ölçümü V_BASE ile (Güç 10 → ×1.00) */
 const run=()=>{let n=0;while(n<3000){n++;if(!stepFrame())break;}return n;}; /* surum-90: oyunla aynı sabit adım */
 const out={};
 // 1) açılış %100
 aim=0;power=100;spinX=0;spinY=0;cue.x=TW*.25;cue.y=TH/2;strikeAt=0;shoot();let fr=run();
 const moved=balls.filter(b=>b.id&&(b.pot||Math.abs(b.x-TW*.72)>60||Math.abs(b.y-TH/2)>60)).length;
 out.break={frames:fr,spread:moved,potted:balls.filter(b=>b.pot&&b.id).length,cue:[Math.round(cue.x),Math.round(cue.y)]};
 // tek top testleri
 const solo=(sy,sx,pw,ang,cx)=>{startGame('2p');for(const b of balls)if(b.id&&b.id!==1){b.pot=true;b.x=-999;}const t=balls.find(b=>b.id===1);
  t.x=TW*.5;t.y=TH/2;t.vx=t.vy=0;cue.x=cx||TW*.25;cue.y=TH/2+(ang||0);cue.vx=cue.vy=0;
  aim=Math.atan2(t.y-cue.y,t.x-cue.x);power=pw;spinX=sx;spinY=sy;shoot();run();return [Math.round(cue.x),Math.round(cue.y),Math.round(t.x),Math.round(t.y),!!t.pot];};
 out.stun=solo(0,0,44);out.draw=solo(1,0,44);out.follow=solo(-1,0,44);out.cut_draw=solo(1,0,44,12);out.draw_near=solo(1,0,60,0,TW*.5-2*R*4); /* surum-112: yakından geri çekme */ /* surum-92: güç eğrisi 2.2 → aynı hız için %44 */
 out.low5=solo(0,0,5);out.low20=solo(0,0,20);
 // yan falso bant: banda 45° ile
 const bank=(sx)=>{startGame('2p');for(const b of balls)if(b.id){b.pot=true;b.x=-999;}cue.x=TW*.3;cue.y=TH*.5;aim=-Math.PI/4;power=45;spinX=sx;spinY=0;shoot();
   let n=0,pos=null;while(n<400){for(let i=0;i<10;i++)physStep(.1);friction();n++;if(cue.vy>0&&!pos)pos=1;if(pos&&cue.y>TH*.3){break;}}return Math.round(Math.atan2(cue.vy,cue.vx)*180/Math.PI);};
 out.bank_left=bank(-1);out.bank_none=bank(0);out.bank_right=bank(1);
 return out;})({})"""


def test_fizik_falso_guc_bant_acilis(game):
    g = game(); g.login()
    r = g.js(SIM)
    temas = 380 - 23.5
    assert r['draw_near'][0] < temas - 40, r['draw_near']  # alt falso (4 çap, %60): beyaz geri çekilir
    assert r['draw'][0] < r['stun'][0] - 30, r          # surum-112: 8 çapta yumuşak vuruşta falso kayma ile söner (referans gibi) ama ileri gidişi kısaltır
    assert r['follow'][0] > temas + 60, r['follow']    # üst falso: beyaz takip eder
    assert r['follow'][0] > r['stun'][0] > r['draw'][0]
    assert r['bank_left'] - r['bank_none'] >= 6 and r['bank_none'] - r['bank_right'] >= 4, r  # yan falso sekme açısını değiştirir
    assert r['low5'][0] - 190 >= 8 and r['low20'][0] > r['low5'][0] + 40, r  # düşük güç: hassas ama hissedilir
    assert r['break']['spread'] >= 10, r['break']      # %100 açılış üçgeni dağıtır
    assert g.js("[pw2v(50)/pw2v(100)<0.32, Math.abs(v2pw(pw2v(37))-37)<0.01, GEXP, Math.round(MAXV*60/TW*100)/100, Math.round(ROLL_RES*3600/(2*R)*100)/100, LIN_DAMP]") == [True, True, 2.2, 3.0, 1.43, 0]  # surum-110: tam güç 3,0 masa boyu/sn  # surum-92: referans video ölçümü
    no_errors(g)


def test_nisan_cizgisi_fizikle_uyumlu(game):
    """surum-83: beyaz topun çarpışma sonrası çizgisi (predictCue) gerçek motorla aynı yere gider."""
    g = game(); g.login()
    r = g.js(r"""(()=>{const res=[];for(const sy of [1,0,-1]){startGame('2p');const t=balls.find(b=>b.id===1);for(const b of balls)if(b.id&&b.id!==1){b.pot=true;b.x=-999;}
      t.x=TW*.55;t.y=TH*.42;t.vx=t.vy=0;cue.x=TW*.3;cue.y=TH*.6;cue.vx=cue.vy=0;aim=aimDraw=Math.atan2(t.y-cue.y+6,t.x-cue.x);spinX=0;spinY=sy;power=60;
      const tp=tracePath(cue.x,cue.y,Math.cos(aim),Math.sin(aim),0,0,null,true),nx=(t.x-tp.gx)/(2*R),ny=(t.y-tp.gy)/(2*R);
      const pr=predictCue(tp.gx,tp.gy,Math.cos(aim),Math.sin(aim),nx,ny,Math.hypot(tp.gx-cue.x,tp.gy-cue.y),120,t),end=pr[pr.length-1];
      power=AIM_REF_PW;shoot(); /* surum-100: çizgi sabit %50 güçle */let hit=false,px=0,py=0,s=0,got=null;
      for(let n=0;n<2000&&!got;n++){for(let i=0;i<10;i++){physStep(.1);if(!hit&&firstHit!==null){hit=true;px=cue.x;py=cue.y;}else if(hit){s+=Math.hypot(cue.x-px,cue.y-py);px=cue.x;py=cue.y;if(s>=120){got=[cue.x,cue.y];break;}}}if(!friction())break;}
      got=got||[cue.x,cue.y];res.push(Math.hypot(got[0]-end[0],got[1]-end[1]));}return res;})()""")
    assert max(r) < 15, r   # predictCue surum-105'ten beri çizilmiyor (eski yol); surum-110 hızıyla en çok ~14,3
    no_errors(g)


def test_kavis_masse_guclu_geri(game):
    """surum-84: referans videolar — kavis (swerve), massé (U dönüşü), güçlü geri falso; falso+açı+güç birlikte."""
    g = game(); g.login()
    r = g.js(r"""(()=>{const out={};
 const one=(sx,sy,el,pw)=>{startGame('2p');for(const b of balls)if(b.id){b.pot=true;b.x=-999;}cue.x=TW*.2;cue.y=TH*.5;aim=0;spinX=sx;spinY=sy;cueElev=el;power=v2pw(pw2v(pw)*(80*23.5/60)/MAXV);shots=1;shoot(); /* surum-110: referans videoların hızı (eski MAXV) korunur; açılış gücü yok */
   let minx=cue.x,maxx=cue.x,maxy=-1e9,miny=1e9,n=0;for(;n<3000;n++){for(let i=0;i<10;i++)physStep(.1);maxx=Math.max(maxx,cue.x);maxy=Math.max(maxy,cue.y);miny=Math.min(miny,cue.y);if(!friction())break;}
   return {end:[Math.round(cue.x),Math.round(cue.y)],maxx:Math.round(maxx),dy:[Math.round(miny-TH*.5),Math.round(maxy-TH*.5)]};};
 out.normal=one(0,0,0,40);out.swerveR=one(.8,0,25,45);out.swerveL=one(-.8,0,25,45);out.masseR=one(.7,.7,75,45);out.drawStrong=one(0,1,0,60);out.drawElev=one(0,1,30,50);
 return out;})()""")
    assert r['normal']['dy'] == [0, 0], r['normal']               # düz vuruş düz gider
    assert r['swerveR']['dy'][1] > 60 and r['swerveL']['dy'][0] < -60, r  # yan falso + kalkık ıstaka → kavis, iki yöne simetrik
    assert r['masseR']['maxx'] < 300 and r['masseR']['end'][0] < 152, r['masseR']  # massé: kısa açılıp geri döner (U)
    assert r['drawStrong']['maxx'] - r['drawStrong']['end'][0] > 150, r  # güçlü geri falso banttan daha geri getirir (surum-112: falso kaymayla 4 kat hızlı söner, 25 çap yolda çoğu gider)
    assert r['drawElev']['end'][0] < r['drawStrong']['end'][0], r   # kalkık ıstakada geri falso daha güçlü (SPIN_KE)
    assert g.js("(()=>{const a=strikeState(10,0,0,0,0,1),b=strikeState(10,0,0,0,60,1);return [a.vx>b.vx, Math.abs(strikeState(10,0,.8,0,0,1).wy)<1e-9]})()") == [True, True]
    no_errors(g)
