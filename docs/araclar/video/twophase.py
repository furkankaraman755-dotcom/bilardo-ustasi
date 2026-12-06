import pickle,numpy as np
def pieces(v):
    D={'ref':544/33.4,'biz':525/33.4}[v]
    T=pickle.load(open(v+'/tracks.pkl','rb'));S=pickle.load(open(v+'/segs.pkl','rb'))
    cue=[s for s in S if s['dur']>1.0 and ((v=='ref' and s['area']>130) or (v=='biz' and 69<s['area']<82))]
    out=[]
    for s in cue:
        tr=T[s['tr']][s['i']:s['j']]
        u=[tr[0]]
        for r in tr[1:]:
            if np.hypot(r[1]-u[-1][1],r[2]-u[-1][2])>0.3: u.append(r)
        u=np.array(u)
        if len(u)<30: continue
        P=u[:,1:3]/D
        # yol uzunluğu boyunca 4 adımlık farkla hız (60 Hz)
        d=(P[4:]-P[:-4])/4*60;sp=np.hypot(d[:,0],d[:,1]);h=np.unwrap(np.arctan2(d[:,1],d[:,0]))
        ev=[k for k in range(2,len(sp)-6) if abs(h[k+5]-h[k])>np.radians(20)]
        cuts=[0];
        for e in ev:
            if e-cuts[-1]>8: cuts.append(e)
        cuts.append(len(sp))
        for a,b in zip(cuts[:-1],cuts[1:]):
            a+=7;b-=3
            if b-a<45 or sp[a]<4: continue
            out.append((s['t0'],sp[a:b],h[a:b]))
    return out
for v in ['ref','biz']:
    R=[]
    for t0,s,h in pieces(v):
        t=np.arange(len(s))/60;best=None
        for k in range(4,len(s)-15):
            p1=np.polyfit(t[:k+1],s[:k+1],1);p2=np.polyfit(t[k:],s[k:],1)
            err=((s[:k+1]-np.polyval(p1,t[:k+1]))**2).sum()+((s[k:]-np.polyval(p2,t[k:]))**2).sum()
            if best is None or err<best[0]: best=(err,k,-p1[0],-p2[0])
        err,k,a1,a2=best
        turn=np.degrees(abs(h[min(k,len(h)-1)]-h[0]));turn2=np.degrees(abs(h[-1]-h[min(k,len(h)-1)]))
        R.append((t0,s[0],k/60,a1,a2,turn,turn2))
    R=np.array(R)
    print(v,'parça',len(R))
    for r in R: print('  %6.1f v %5.1f  1.evre %.2f sn yavaşlama %5.1f  → sonra %4.1f çap/sn² | 1.evrede dönüş %3.0f° sonra %3.0f°'%tuple(r))
    m=R[:,3]>R[:,4]+1.5
    print(' ÖZET: belirgin kayma evresi olan parça %d/%d; o parçalarda kayma yavaşlaması medyan %.1f, süre medyan %.2f sn, kayma sırasında yön dönüşü medyan %.0f°'%(m.sum(),len(R),np.median(R[m,3]),np.median(R[m,2]),np.median(R[m,5])))
