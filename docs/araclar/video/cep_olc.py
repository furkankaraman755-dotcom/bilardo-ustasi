import cv2,numpy as np,sys
# köşe cep geometrisi: bant yüzü çizgileri, çene burnu, delik çemberi (top çapı biriminde, oyun alanı köşesine göre)
S={'ref':([(150,87),(694,88),(150,365),(694,365)],544/33.4,[30,60,120,150]),'biz':([(161,84),(686,84),(161,354),(686,354)],525/33.4,[30,58,110,140])}
for v,(P,D,ts) in S.items():
    cap=cv2.VideoCapture(v+'.mp4');fr=[]
    for t in ts:
        cap.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,f=cap.read();fr.append(cv2.cvtColor(f,cv2.COLOR_BGR2HSV)[...,2].astype(float))
    V=np.median(fr,0)
    res=[]
    for (x,y) in P:
        sx=1 if x<424 else -1;sy=1 if y<200 else -1
        def face(axis):
            # bant→çuha geçişi: bant bölgesinde en parlak satırdan sonra en büyük düşüş
            vals=[]
            for k in (3,4,5):
                if axis=='y':
                    col=V[:,int(x+sx*k*D)];prof=[col[int(y+sy*i)] for i in range(-6,14)]
                else:
                    row=V[int(y+sy*k*D),:];prof=[row[int(x+sx*i)] for i in range(-6,14)]
                prof=np.array(prof);d=prof[1:]-prof[:-1];i=np.argmin(d)  # en büyük düşüş
                hi=np.argmax(prof[:i+1])
                vals.append((i+0.5-6,hi-6))
            return np.median([a for a,b in vals]),int(np.median([b for a,b in vals]))
        fy,hy=face('y');fx,hx=face('x')
        # çene burnu: parlak satır boyunca delikten dışarı, parlaklık eşiği (bantın %70'i) ilk aşıldığı yer
        row=np.array([V[int(y+sy*hy),int(x+sx*i)] for i in range(0,int(4*D))]);thr=0.8*np.median(row[int(2.5*D):])
        nx=next(i for i in range(len(row)) if row[i]>=thr and row[i:i+3].min()>=thr*0.9)
        col=np.array([V[int(y+sy*i),int(x+sx*hx)] for i in range(0,int(4*D))]);thr=0.8*np.median(col[int(2.5*D):])
        ny=next(i for i in range(len(col)) if col[i]>=thr and col[i:i+3].min()>=thr*0.9)
        # köşe (iki yüzün kesişimi) = (fx,fy) delik merkezine göre
        nose_top=(nx-fx)/D; nose_left=(ny-fy)/D
        res.append((fx/D,fy/D,nose_top,nose_left))
        print(v,(x,y),'yüz çizgileri delik merkezinden x %.2f y %.2f çap | çene burnu köşeden: uzun bant %.2f, kısa bant %.2f çap'%(fx/D,fy/D,nose_top,nose_left))
    r=np.array(res);n=r[:,2:].mean()
    print(' ',v,'ORTALAMA: burun köşeden %.2f çap → ağız (burun-burun) %.2f çap; delik merkezi yüzlerin %.2f çap gerisinde'%(n,n*2**.5,r[:,:2].mean()))
