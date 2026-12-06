# bordo/mavi: deliğin ölçüsü = halkanın iç kenarı (ray tarafındaki yay), böylece halka yeni deliğe yapışık kalır
from PIL import Image
import numpy as np, math, json
def fit(pts):
    A=np.c_[2*pts[:,0],2*pts[:,1],np.ones(len(pts))];b=(pts**2).sum(1)
    cx,cy,c=np.linalg.lstsq(A,b,rcond=None)[0];return cx,cy,math.sqrt(c+cx*cx+cy*cy)
M=json.load(open('olcum.json'))
for nm,f,thr in (('bordo','masa/bordo.webp',150),('mavi','masa/mavi.png',150)):
    im=np.array(Image.open(f).convert('RGB')).astype(float);L=im.max(2);H,W=L.shape
    out=[]
    for i,(gx,gy,r0) in enumerate(M[nm]['holes']):
        top=gy<H/2;left=gx<W/2;side=i in (1,4)
        if side: arc=(190,350) if top else (10,170)
        else:
            base=225 if (top and left) else 315 if (top and not left) else 135 if left else 45
            arc=(base-80,base+80)
        for it in range(4):
            pts=[]
            for a in np.arange(arc[0],arc[1],2):
                t=math.radians(a);dx,dy=math.cos(t),math.sin(t)
                for r in range(10,200):
                    x=int(gx+r*dx);y=int(gy+r*dy)
                    if not(0<=x<W and 0<=y<H):break
                    if L[y,x]>thr: pts.append((gx+r*dx,gy+r*dy));break
            gx,gy,rr=fit(np.array(pts))
        out.append([round(gx,1),round(gy,1),round(rr,1)])
    print(nm,'eski',M[nm]['holes']);print(nm,'halka',out)
    M[nm]['holes']=out
json.dump(M,open('olcum.json','w'))
