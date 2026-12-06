"""Masa görselini oyunun fizik geometrisine oturtur (surum-113 ölçüleri, şablon 2400x1319).
1) bant iç kenarı hizası (eksen başına ölçek+kaydırma) 2) her cepte radyal bükme: delik doğru yere ve boya, halka sürekli
3) cep boğazı (iki çene arası, delik dışı) çuha ile doldurulur: fazla uzun bant ucu kesilir, çene 45° (köşe) / şablon açısı (orta)."""
import cv2, numpy as np, json, sys, math
W,H=2400,1319
SX,SY=2400/844,1319/464
X0,X1=42*SX,(42+760)*SX; Y0,Y1=42*SY,(42+380)*SY
CORNER_R,SIDE_R=66,51
TGT=[(-12,-12,CORNER_R,'c'),(760+12,-12,CORNER_R,'c'),(-12,380+12,CORNER_R,'c'),(760+12,380+12,CORNER_R,'c'),(380,-21,SIDE_R,'s'),(380,380+21,SIDE_R,'s')]
TGT=[((u+42)*SX,(v+42)*SY,r,k) for u,v,r,k in TGT]
def sstep(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
RING_Q={}
def run(nm,src,meas,felt_off,out,ring_q=None):
    global RING_Q;RING_Q=ring_q or {}
    im=cv2.imread(src,cv2.IMREAD_COLOR).astype(np.float32)
    l,t,r,b=meas['nose'];kx=(X1-X0)/(r-l);ky=(Y1-Y0)/(b-t)
    A=np.float32([[kx,0,X0-l*kx],[0,ky,Y0-t*ky]])
    al=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    hm=meas['holes'];hm=[hm[0],hm[2],hm[3],hm[5],hm[1],hm[4]]  # ölçüm sırası (SÜ,üst orta,SağÜ,SA,alt orta,SağA) → TGT sırası
    holes=[(kx*cx+A[0,2],ky*cy+A[1,2],rr*(kx+ky)/2) for cx,cy,rr in hm]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    mx,my=xx.copy(),yy.copy()
    for (ctx_,cty,rt,k),(csx,csy,rs) in zip(TGT,holes):
        q=RING_Q.get(k,1.0)  # q>1: delik + halka birlikte aynı oranla ölçeklenir (halka biçimi korunur), dışı yavaşça eski yerine döner
        shift=math.hypot(csx-ctx_,csy-cty);Ro=max(q*rt,q*rs)+shift+(60 if k=='c' else 45)
        dx,dy=xx-ctx_,yy-cty;rho=np.sqrt(dx*dx+dy*dy)+1e-6
        inn=rho<q*rt;mid=(rho>=q*rt)&(rho<Ro)
        mx[inn]=csx+dx[inn]*rs/rt;my[inn]=csy+dy[inn]*rs/rt
        tt=(rho[mid]-q*rt)/(Ro-q*rt);ux,uy=dx[mid]/rho[mid],dy[mid]/rho[mid]
        mx[mid]=(1-tt)*(csx+ux*q*rs)+tt*xx[mid];my[mid]=(1-tt)*(csy+uy*q*rs)+tt*yy[mid]
    wp=cv2.remap(al,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    # bükme sadece ray tarafında ve deliğin içinde; çuha (oyun alanı) bükülmez
    inrect=np.clip(np.minimum.reduce([xx-X0,X1-xx,yy-Y0,Y1-yy])/2+.5,0,1)
    inhole=np.zeros_like(xx)
    for (cx,cy,rt,k) in TGT: inhole=np.maximum(inhole,np.clip((rt+3-np.sqrt((xx-cx)**2+(yy-cy)**2))/2+.5,0,1))
    wgt=np.maximum(1-inrect,inhole)[...,None]
    wp=al*(1-wgt)+wp*wgt
    # cep boğazı: çuha dokusu (iç bölgeden ötelenmiş), deliğe yaklaştıkça koyulaşır
    res=wp.copy()
    for (cx,cy,rt,k),(csx,csy,rs) in zip(TGT,holes):
        sx=1 if cx<W/2 else -1; sy=1 if cy<H/2 else -1
        d_old=np.sqrt((xx-csx)**2+(yy-csy)**2)-rs;d_new=np.sqrt((xx-cx)**2+(yy-cy)**2)-rt
        m=(1-sstep(4,12,d_old))*np.clip(d_new+.5,0,1)*inrect
        if m.max()<=0: continue
        oy=(0 if k=='c' else 40)*sy;ox=(40 if k=='c' else 0)*sx
        fm=cv2.remap(wp,xx+ox,yy+oy+(30*sy if k=='c' else 0),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        res=res*(1-m[...,None])+fm*m[...,None]
    wp=res.copy()
    for (cx,cy,rt,k) in TGT:
        sx=1 if cx<W/2 else -1; sy=1 if cy<H/2 else -1
        if k=='c':
            # yerel (sol-üst) koordinat: a=x', b=y' köşeden içeri
            a=(xx-(0 if sx>0 else W))*sx; bb=(yy-(0 if sy>0 else H))*sy
            ax0=X0 if sx>0 else W-X1; by0=Y0 if sy>0 else H-Y1
            J=201-118  # çene: bant hizasında köşeden 201-118=83 px sonra 45° (şablon)
            d1=(a-bb)-(J+(ax0-118)-(by0-118)); d2=(bb-a)-(J+(by0-118)-(ax0-118))  # iki çeneye işaretli uzaklık*√2
            inside=np.minimum(-d1,-d2)/math.sqrt(2)          # >0: iki çenenin arası
            front=((ax0+J)+by0)-(a+bb)                         # >0: ağız çizgisinin cep tarafı
            behind=(a+bb)-2*(ax0-42*SX+(-12+42)*SX)  # deliğin arkası (köşe tarafı) ray kalır
            m=np.clip(inside+.5,0,1)*sstep(-6,10,front/math.sqrt(2))*np.clip(behind/math.sqrt(2)+.5,0,1)
        else:
            bb=(yy-(0 if sy>0 else H))*sy; by0=Y0 if sy>0 else H-Y1
            xl=-0.2266*(bb+118-by0)+1159.6; xr=0.2255*(bb+118-by0)+1238.7
            m=np.clip(np.minimum(xx-xl,xr-xx)+.5,0,1)*sstep(-10,6,by0-bb)*np.clip(bb-(by0-(42-21)*SY)+.5,0,1)  # deliğin arkası ray kalır; ağızdan çuhaya yumuşak geçiş
        dist=np.sqrt((xx-cx)**2+(yy-cy)**2)-rt
        m=m*np.clip(dist+.5,0,1)
        if m.max()<=0: continue
        fx,fy=felt_off;ox=(fx if k=='c' else 0)*(1 if sx>0 else -1);oy=(fy if k=='c' else 160)*(1 if sy>0 else -1)
        fm=cv2.remap(wp,xx+ox,yy+oy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        shade=1.0  # Furkan: cep ağzında çukur yok, masa düz
        res=res*(1-m[...,None])+fm*shade*m[...,None]
    # çene yüzleri: bant renginde ince çizgi (kesilen bant ucu bitmiş görünsün)
    def seg_line(p0,p1,col,wid=7):
        nonlocal res
        (x0,y0),(x1,y1)=p0,p1;vx,vy=x1-x0,y1-y0;L2=vx*vx+vy*vy
        tt=np.clip(((xx-x0)*vx+(yy-y0)*vy)/L2,0,1);d=np.sqrt((xx-x0-tt*vx)**2+(yy-y0-tt*vy)**2)
        a=np.clip(wid/2-d+.5,0,1)[...,None];res=res*(1-a)+np.array(col,np.float32)*a
    for (cx,cy,rt,k) in TGT:
        sx=1 if cx<W/2 else -1; sy=1 if cy<H/2 else -1
        fx=lambda a:a if sx>0 else W-a; fy=lambda b:b if sy>0 else H-b
        if k=='c':
            J=201
            segs=[((J,Y0),'h'),((X0,J),'v')]
            for (pa,pb),o in segs:
                p0=(fx(pa),fy(pb));L=(pa+pb-2*85.3)/math.sqrt(2)-rt  # çene boyu: ağızdan deliğe kadar
                p1=(fx(pa-L/math.sqrt(2)*1.0),fy(pb-L/math.sqrt(2)*1.0))
                smp=(fx(pa+25),fy(Y0-4)) if o=='h' else (fx(X0-4),fy(pb+25))
                col=wp[int(smp[1]),int(smp[0])]
                seg_line(p0,p1,col)
        else:
            for xb in (1132.8,1265.3):
                p0=(xb,fy(Y0));xt=1159.6-0.2266*(118-35) if xb<1200 else 1238.7+0.2255*(118-35)
                p1=(xt+(-2 if xb<1200 else 2),fy(Y0-(Y0-(42-21)*SY)*.75));smp=(xb+(-70 if xb<1200 else 70),fy(Y0-7))
                seg_line(p0,p1,wp[int(smp[1]),int(smp[0])])
    # delik içi: tam siyaha yakın, kenarda yumuşak
    for (cx,cy,rt,k) in TGT:
        dist=np.sqrt((xx-cx)**2+(yy-cy)**2)
        hm=np.clip(rt-dist+.5,0,1)[...,None]
        res=res*(1-hm*.35)
    cv2.imwrite(out,np.clip(res,0,255).astype(np.uint8))
    return dict(kx=kx,ky=ky,holes=holes)
if __name__=='__main__':
    M=json.load(open('olcum.json'))
    cfg={'yesil':('masa/yesil.png',(450,320),{}),'bordo':('masa/bordo.webp',(450,320),{'s':1.45}),'mavi':('masa/mavi.png',(450,320),{'s':1.45})}
    for nm in (sys.argv[1:] or cfg):
        src,fo,q=cfg[nm];print(nm,run(nm,src,M[nm],fo,f'out_{nm}.png',q))
