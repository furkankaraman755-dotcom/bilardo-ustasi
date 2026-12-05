"""Istaka görselini (koyu/siyah zeminli) şeffaf ve standart hizaya getirir — surum-103 Kızıl Taç'ta kullanıldı.
Çıktı: 2048×256 RGBA (1024×128 oranı), kabza sol kenarda 8 px boşlukla, uç TAM sağ kenarda, şaft dikey ortada.
Gövde (kabza, sap, şaft) sütun sütun taranıp tam opak yapılır; duman/alev/ışık parlaklığa göre yarı saydam kalır.
Yeni görselde ölçülecekler (kaynak piksel): butt = kabzanın sol ucu x, tip = ucun sivri noktası x, cy = şaftın orta çizgisi y,
segs = [(x0, x1, yarı kalınlık sınırı)] parçalar (taç/kabza, sap, bilezik, şaft), crown = taç kutusu (x0,x1,y0,y1).
Kullanım: aşağıdaki iki satırı yeni görselin yolu ve ölçüleriyle değiştir, `python3 istaka_seffaf_hizala.py` çalıştır,
çıkan .webp'yi `a/<md5 ilk 12>.webp` olarak koy. Gereken: numpy, opencv (cv2), scipy, Pillow (sadece Claude'un çalışma ortamında; CI'da yok)."""
import numpy as np, cv2
from scipy.ndimage import median_filter
from PIL import Image
OW,OH=2048,256
def matte(img,butt,tip,cy,segs,T,crown=None,k=9):
    """segs: [(x0,x1,yarı_kalınlık_sınırı)] kaynak px. Her sütunda şaft merkezinden yukarı/aşağı dolu kısım taranır → tam opak gövde.
    Gövde dışı (duman, alev, ışık) parlaklığa göre yarı saydam."""
    s=(OW-8)/(tip-butt)
    M=np.float32([[s,0,8-butt*s],[0,s,OH/2-cy*s]])
    w=np.clip(cv2.warpAffine(img.astype(np.float32),M,(OW,OH),flags=cv2.INTER_LANCZOS4,borderValue=(3,3,4)),0,255)
    bg=np.array([3.0,3.2,4.5]);m=(w-bg).max(axis=2)
    soft=np.clip((m-4)/55.0,0,1)**0.85
    lim=np.zeros(OW)
    for x0,x1,h in segs:
        a=int(max(0,(x0-butt)*s+8));b=int(min(OW,(x1-butt)*s+8));lim[a:b]=np.maximum(lim[a:b],h*s)
    top=np.full(OW,OH/2);bot=np.full(OW,OH/2);c=OH//2
    for x in range(OW):
        L=int(lim[x])
        if L<=0:continue
        y=c;miss=0;t=c
        while y>c-L and y>0:
            y-=1
            if m[y,x]>T:t=y;miss=0
            else:
                miss+=1
                if miss>=3:break
        top[x]=t
        y=c;miss=0;bb=c
        while y<c+L and y<OH-1:
            y+=1
            if m[y,x]>T:bb=y;miss=0
            else:
                miss+=1
                if miss>=3:break
        bot[x]=bb
    top=median_filter(top,9);bot=median_filter(bot,9)
    yy=np.arange(OH)[:,None]
    solid=((yy>=top[None,:])&(yy<=bot[None,:])&(lim[None,:]>0)).astype(np.float32)
    if crown:
        x0,x1,y0,y1=crown;X0=int((x0-butt)*s+8);X1=int((x1-butt)*s+8);Y0=int((y0-cy)*s+OH/2);Y1=int((y1-cy)*s+OH/2)
        X0=max(0,X0);Y0=max(0,Y0);X1=min(OW,X1);Y1=min(OH,Y1)
        cm=np.zeros((OH,OW),np.uint8);cm[Y0:Y1,X0:X1]=(m[Y0:Y1,X0:X1]>12).astype(np.uint8)
        cm=cv2.morphologyEx(cm,cv2.MORPH_CLOSE,np.ones((k,k),np.uint8))
        ff=cm.copy();mk=np.zeros((OH+2,OW+2),np.uint8);cv2.floodFill(ff,mk,(0,0),1);cm=((cm>0)|(ff==0)).astype(np.float32)
        solid=np.maximum(solid,cm)
    solid=cv2.GaussianBlur(solid,(0,0),0.9)
    a=np.maximum(soft,solid)
    rgb=np.clip((w-bg*(1-a[...,None]))/np.maximum(a,1e-3)[...,None],0,255)
    out=np.dstack([rgb,a*255]).astype(np.uint8);out[a<0.02]=0
    return out
f2=np.asarray(Image.open('/mnt/user-data/uploads/837ed876-image.jpg').convert('RGB')).astype(np.float32)
f1=np.mean([np.asarray(Image.open(f'/tmp/ist/src/f{k:02d}.png').convert('RGB')).astype(np.float32) for k in range(1,6)],axis=0)
o2=matte(f2,107,1950,565,[(100,300,98),(300,580,50),(580,700,26),(700,1950,13)],14,crown=(100,300,470,665),k=9)
o1=matte(f1,26,612,178,[(24,92,25),(92,152,15),(152,215,11),(215,612,5)],14,crown=(24,92,155,203),k=13)
for n,o in (('1',o1),('2',o2)):
    Image.fromarray(o,'RGBA').save(f'/tmp/ist/out/form{n}.png');Image.fromarray(o,'RGBA').save(f'/tmp/ist/out/form{n}.webp',quality=90,method=6)
W=Image.new('RGB',(1200,560),(46,140,200))
for i,n in enumerate(('1','2')):
  o=Image.open(f'/tmp/ist/out/form{n}.png')
  for j,x0 in enumerate((0,900,1648)):
    cr=o.crop((x0,64,x0+400,192));W.paste(cr,(j*400,i*280),cr)
W.save('/tmp/ist/out/zoom.png')
bgc=Image.new('RGB',(OW,OH*2+20),(46,140,200))
for i,n in enumerate(('1','2')):
  o=Image.open(f'/tmp/ist/out/form{n}.png');bgc.paste(o,(0,i*(OH+20)),o)
bgc.resize((OW//2,(OH*2+20)//2)).save('/tmp/ist/out/kontrol.png')
