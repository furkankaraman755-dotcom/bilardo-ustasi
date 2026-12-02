"""surum-81 fizik: karesel güç eğrisi, gerçek falso (w dönüşü), bant 0.85, çoklu çarpışma, açılış dağılımı."""
from conftest import no_errors

SIM = r"""((cfg)=>{
 startGame('2p');
 const run=()=>{let n=0;while(n<3000){let vm=0;for(const b of balls)if(!b.pot)vm=Math.max(vm,Math.abs(b.vx)+Math.abs(b.vy));const ns=Math.max(10,Math.min(40,Math.ceil(vm/2.2)));for(let i=0;i<ns;i++)physStep(1/ns);n++;if(!friction())break;}return n;};
 const out={};
 // 1) açılış %100
 aim=0;power=100;spinX=0;spinY=0;cue.x=TW*.25;cue.y=TH/2;strikeAt=0;shoot();let fr=run();
 const moved=balls.filter(b=>b.id&&(b.pot||Math.abs(b.x-TW*.72)>60||Math.abs(b.y-TH/2)>60)).length;
 out.break={frames:fr,spread:moved,potted:balls.filter(b=>b.pot&&b.id).length,cue:[Math.round(cue.x),Math.round(cue.y)]};
 // tek top testleri
 const solo=(sy,sx,pw,ang)=>{startGame('2p');for(const b of balls)if(b.id&&b.id!==1){b.pot=true;b.x=-999;}const t=balls.find(b=>b.id===1);
  t.x=TW*.5;t.y=TH/2;t.vx=t.vy=0;cue.x=TW*.25;cue.y=TH/2+(ang||0);cue.vx=cue.vy=0;
  aim=Math.atan2(t.y-cue.y,t.x-cue.x);power=pw;spinX=sx;spinY=sy;shoot();run();return [Math.round(cue.x),Math.round(cue.y),Math.round(t.x),Math.round(t.y),!!t.pot];};
 out.stun=solo(0,0,40);out.draw=solo(1,0,40);out.follow=solo(-1,0,40);out.cut_draw=solo(1,0,40,12);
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
    assert r['draw'][0] < temas - 40, r['draw']        # alt falso: beyaz geri çekilir
    assert r['follow'][0] > temas + 60, r['follow']    # üst falso: beyaz takip eder
    assert r['follow'][0] > r['stun'][0] > r['draw'][0]
    assert r['bank_left'] - r['bank_none'] >= 6 and r['bank_none'] - r['bank_right'] >= 4, r  # yan falso sekme açısını değiştirir
    assert r['low5'][0] - 190 >= 8 and r['low20'][0] > r['low5'][0] + 40, r  # düşük güç: hassas ama hissedilir
    assert r['break']['spread'] >= 10, r['break']      # %100 açılış üçgeni dağıtır
    assert g.js("[pw2v(50)/pw2v(100)<0.32, Math.abs(v2pw(pw2v(37))-37)<0.01, CUSH_E]") == [True, True, 0.85]
    no_errors(g)
