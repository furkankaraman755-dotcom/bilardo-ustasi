"""surum-91: referans video tarzı nişan — hayalet top, hedef çizgisi her temasta (ince vuruşta da), boy = 4 çap × cos(kesme),
beyazın sekme çizgisi en çok 3 çap."""
from conftest import no_errors


def test_hedef_cizgisi_ince_vurusta_da_cizilir(game):
    g = game(seed=3); g.login()
    r = g.js(r"""(()=>{startGame('2p');const t=balls.find(b=>b.id===3),a0=Math.atan2(t.y-cue.y,t.x-cue.x),AM=aimMax(cueById(save.cue));
      const out=[];
      for(let d=-0.06;d<0.06;d+=0.0005){aim=aimDraw=a0+d;_aimC=null;const tp=aimTrace(Math.cos(aim),Math.sin(aim),AM);if(!tp.b)continue;
        const ob=tp.b,nd=Math.hypot(ob.x-tp.gx,ob.y-tp.gy),nx=(ob.x-tp.gx)/nd,ny=(ob.y-tp.gy)/nd,vl=Math.hypot(tp.vx,tp.vy),ldx=tp.vx/vl,ldy=tp.vy/vl;
        const L=aimTargetLine(ob,nx,ny,ldx,ldy),len=Math.hypot(L[1][0]-L[0][0],L[1][1]-L[0][1]),c=ldx*nx+ldy*ny;
        const old=rayLine(ob.x+nx*R,ob.y+ny*R,nx,ny,200,ob),oldLen=Math.hypot(old[1][0]-old[0][0],old[1][1]-old[0][1]);
        const w=rayWall(ob.x,ob.y,nx,ny),want=Math.min(aimL(cueById(save.cue))*Math.max(0,Math.min(1,c)),w.t!=null&&isFinite(w.t)?w.t:1e9);
        out.push({id:ob.id,len,c,want,start:Math.hypot(L[0][0]-ob.x,L[0][1]-ob.y),dir:len>1e-9?((L[1][0]-L[0][0])*nx+(L[1][1]-L[0][1])*ny)/len:1,oldLen});}
      return out;})()""")
    assert len(r) > 20
    for c in r:
        assert c['start'] < 1e-9 and c['dir'] > 0.9999, c        # merkezden, temas normali yönünde
        assert abs(c['len'] - c['want']) < 1e-6, c                # surum-101: L·cos(θ) (L = Nişan'a göre), bantta biter
        assert c['len'] <= 4 * 2 * 11.75 + 1e-6, c                 # en çok AIM_LEN_MAX (surum-105: 4 çap)
    assert any(c['oldLen'] < 1 for c in r)                         # eski hata: bitişik topta boy 0'dı
    no_errors(g)


def test_hedef_boyu_kesme_acisina_bagli_ve_beyaz_sekme_kisa(game):
    g = game(); g.login()
    r = g.js(r"""(()=>{startGame('2p');for(const b of balls)if(b.id&&b.id!==1){b.pot=true;b.x=-999;b.y=-999;}
      const t=balls.find(b=>b.id===1);t.x=TW*.6;t.y=TH/2;cue.x=TW*.6-3*2*R;cue.y=TH/2; /* surum-101: ilk çizgi kısa, hedef 3 çap */const AM=AIM_FULL,out=[];
      for(const off of [0,.4,.8,1.2,1.6]){const ty=t.y+off*R,a=Math.atan2(ty-cue.y,t.x-cue.x);aim=aimDraw=a;_aimC=null;
        for(const sy of [0,-1,1]){spinY=sy;spinX=0;_aimC=null;const tp=aimTrace(Math.cos(a),Math.sin(a),AM);if(!tp.b)continue;
          const ob=tp.b,nd=Math.hypot(ob.x-tp.gx,ob.y-tp.gy),nx=(ob.x-tp.gx)/nd,ny=(ob.y-tp.gy)/nd,vl=Math.hypot(tp.vx,tp.vy),ldx=tp.vx/vl,ldy=tp.vy/vl;
          const L=aimTargetLine(ob,nx,ny,ldx,ldy),len=Math.hypot(L[1][0]-L[0][0],L[1][1]-L[0][1]),c=ldx*nx+ldy*ny;
          const pc=predictCue(tp.gx,tp.gy,ldx,ldy,nx,ny,Math.hypot(tp.gx-cue.x,tp.gy-cue.y),deflectL(Math.max(0,Math.min(1,c))),ob,tp.st0);let pl=0;for(let i=1;i<pc.length;i++)pl+=Math.hypot(pc[i][0]-pc[i-1][0],pc[i][1]-pc[i-1][1]);
          const main=[[cue.x,cue.y],...tp.pts.slice(1)],e=main[main.length-1]; /* surum-111: çizilen ana çizgi kırpılmaz */
          out.push({off,sy,len,want:aimL(cueById(save.cue))*c,dmax:deflectL(Math.max(0,Math.min(1,c))),pl,endGap:Math.hypot(e[0]-tp.gx,e[1]-tp.gy)});}}
      spinY=0;drawAim();return out;})()""")
    assert len(r) >= 12
    for c in r:
        assert abs(c['len'] - c['want']) < 1e-6, c                 # surum-101: boy = L × cos(kesme)
        assert c['pl'] <= c['dmax'] + 0.5, c                       # beyaz sapma ≤ 0,65·L·sin(θ)
        assert c['endGap'] < 0.05, c                               # surum-111: ana çizgi hayalet topun merkezinde biter
    full = [c for c in r if c['off'] == 0][0]
    assert full['len'] > 0.99 * 2 * 2 * 11.75                       # tam vuruş: L (Başlangıç = Nişan 0 → 2 çap, surum-105)
    no_errors(g)
