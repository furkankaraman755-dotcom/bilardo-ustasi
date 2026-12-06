from PIL import Image, ImageDraw
import numpy as np, math, json, sys
CRIT={'bordo':lambda p:(p[1]/(p[0]+1)>.3) or p[0]>100,
      'mavi':lambda p:p[1]>150 or p[2]>235,
      'yesil':lambda p:p[1]>140 and p[0]<120}
FILES={'bordo':'masa/bordo.webp','mavi':'masa/mavi.png','yesil':'masa/yesil.png'}
def fit(pts):
    A=np.c_[2*pts[:,0],2*pts[:,1],np.ones(len(pts))];b=(pts**2).sum(1)
    cx,cy,c=np.linalg.lstsq(A,b,rcond=None)[0];return cx,cy,math.sqrt(c+cx*cx+cy*cy)
def measure(nm,thr=40):
    im=np.array(Image.open(FILES[nm]).convert('RGB')).astype(float);H,W=im.shape[:2];L=im.max(2);cr=CRIT[nm]
    def scan(x,y,dx,dy):
        while 0<x<W-1 and 0<y<H-1 and not cr(im[y,x]): x+=dx;y+=dy
        return x-dx,y-dy
    top=np.median([scan(x,H//2,0,-1)[1] for x in range(400,2000,100) if abs(x-1200)>200])
    bot=np.median([scan(x,H//2,0,1)[1] for x in range(400,2000,100) if abs(x-1200)>200])
    lef=np.median([scan(W//2,y,-1,0)[0] for y in range(350,970,50)])
    rig=np.median([scan(W//2,y,1,0)[0] for y in range(350,970,50)])
    holes=[]
    for (gx,gy) in [(110,105),(1200,85),(W-110,105),(110,H-105),(1200,H-85),(W-110,H-105)]:
        for it in range(5):
            pts=[]
            for a in np.arange(0,360,2):
                t=math.radians(a);dx,dy=math.cos(t),math.sin(t)
                for r in range(3,170):
                    x=int(gx+r*dx);y=int(gy+r*dy)
                    if not(0<=x<W and 0<=y<H):break
                    if L[y,x]>thr: pts.append((gx+r*dx,gy+r*dy));break
            gx,gy,rr=fit(np.array(pts))
        holes.append([round(gx,1),round(gy,1),round(rr,1)])
    return dict(nose=[float(lef),float(top),float(rig),float(bot)],holes=holes)
if __name__=='__main__':
    out={}
    for nm in FILES:
        out[nm]=measure(nm);print(nm,out[nm])
    json.dump(out,open('olcum.json','w'))
    for nm in FILES:
        img=Image.open(FILES[nm]).convert('RGB');d=ImageDraw.Draw(img);m=out[nm]
        l,t,r,b=m['nose'];d.rectangle((l,t,r,b),outline=(255,0,255),width=3)
        for (cx,cy,rr) in m['holes']: d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=(255,0,255),width=3)
        c=Image.new('RGB',(1240,700));c.paste(img.crop((0,0,620,350)),(0,0));c.paste(img.crop((900,0,1520,350)),(620,0))
        c.paste(img.crop((0,969,620,1319)),(0,350));c.paste(img.crop((1780,969,2400,1319)),(620,350));c.save(f'olc_{nm}.png')
