"""Pixel-art character rig: poses -> frame-based sprite sheets.
Every frame has two layers: 'under' (body) and 'over' (near arm + prop).
Heads live on their own sheet so any expression works with any pose."""
import numpy as np, math
CW,CH=96,120; GX,GY=48,114           # cell size, ground anchor
def h(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def R(*c): return [h(x) for x in c]   # ramp: dark, mid, light
SKIN={'him':R('#a8683f','#d3935f','#ecb581'),'her':R('#cf9583','#f3c7ae','#ffe3d0')}
HAIR={'him':R('#0f1017','#22232f','#454a5e'),'her':R('#3a2320','#64402f','#99694a')}
BLACK=R('#14141d','#262736','#41445a'); NAVY=R('#17224a','#293a70','#4a62a3'); WHITE=R('#a9b4d6','#e6ebf8','#ffffff')
SHOE=R('#0c0c14','#1d1d2a','#3c3f55'); GREY=R('#6a6c7d','#9b9dad','#c6c8d4'); WINE=R('#451521','#73242f','#9c3c45')
KNIT=R('#1d1a2c','#332d47','#544b6c'); BEIGE=R('#8a6f56','#b9997a','#dcc3a3'); PARKA=R('#15171f','#2b2f3a','#4a505f')
HOOD=R('#8b8492','#bdb5bd','#e2dce0'); STEEL=R('#56658c','#93a5cb','#dfe9fb'); SUIT=R('#8896bd','#d4def2','#ffffff')
JEAN=R('#1c2744','#2f406a','#4a6296')
def new(w=CW,hh=CH): return np.zeros((hh,w,4),np.uint8)
def px(b,x,y,c):
    x=int(round(x));y=int(round(y))
    if 0<=x<b.shape[1] and 0<=y<b.shape[0]: b[y,x,:3]=c; b[y,x,3]=255
def limb(b,p0,p1,r0,r1,ramp,L=(.5,-.85)):
    ys,xs=np.mgrid[0:b.shape[0],0:b.shape[1]].astype(float)
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; q=dx*dx+dy*dy or 1e-6
    t=np.clip(((xs-p0[0])*dx+(ys-p0[1])*dy)/q,0,1)
    ox,oy=xs-(p0[0]+t*dx),ys-(p0[1]+t*dy); r=r0+(r1-r0)*t
    m=np.hypot(ox,oy)<=r; s=(ox*L[0]+oy*L[1])/np.maximum(r,.1)
    for k,cond in enumerate((s<-.3,(s>=-.3)&(s<=.42),s>.42)):
        w=m&cond; b[w,:3]=ramp[k]; b[w,3]=255
def poly(b,pts,c):
    from PIL import Image,ImageDraw
    im=Image.new('L',(b.shape[1],b.shape[0]));ImageDraw.Draw(im).polygon([(round(x),round(y)) for x,y in pts],fill=255,outline=255)
    m=np.array(im)>0;b[m,:3]=c;b[m,3]=255
def outline(b,k=.42,tint=(12,16,44)):
    a=b[...,3]>0; out=b.copy()
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)):
        s=np.roll(np.roll(b,dy,0),dx,1); m=(s[...,3]>0)&~a&(out[...,3]==0)
        out[m,:3]=(s[m,:3]*k*.6+np.array(tint)*.6).clip(0,255).astype(np.uint8); out[m,3]=255
    return out
def ik(a,t,l1,l2,bend):
    dx,dy=t[0]-a[0],t[1]-a[1]; d=math.hypot(dx,dy) or .01; m=l1+l2-.05
    if d>m: t=(a[0]+dx*m/d,a[1]+dy*m/d); dx,dy=t[0]-a[0],t[1]-a[1]; d=m
    A=(l1*l1-l2*l2+d*d)/(2*d); H=math.sqrt(max(l1*l1-A*A,0)); 
    return (a[0]+A*dx/d-bend*H*dy/d, a[1]+A*dy/d+bend*H*dx/d), t
def shade(r,u,dk=-.55,lt=.6): return r[0] if u<dk else r[2] if u>lt else r[1]

# ---------- outfits: torso colour callbacks (u -1..1 back->front, v 0 shoulder..1 hip) ----------
def t_plain(r,neck=None):
    def f(u,v,view,x,y):
        if neck and v<.09 and abs(u-(.25 if view=='side' else 0))<.55: return neck[1]
        if (x*2+y*3)%11==0 and v>.45: return r[0]
        return shade(r,u)
    return f
def sash(u,v,view,c,edge,s=1):
    if view=='back': u=-u
    d=(u*s)*.62+(.52-v)*1.05
    if abs(d)<.34: return edge if .2<abs(d)<.29 else (c[2] if d>.02 else c[1])
def t_gradhim(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view!='back':
        s=sash(u,v,view,NAVY,h('#dfe6f5'),-1)
        if v<.5 and abs(u-f)<.42*(1-v/.5):
            if abs(u-f)<.13+v*.1: return h('#d8343c') if v>.04 else h('#a81f2c')
            return WHITE[1] if u<f+.2 else WHITE[2]
        if s: return s
        if u<-.15 and v<.42 and abs(((u+.62)*2.4)**2+v*.0-(v*3.0-.22))<.22: return h('#c9d2e4')
        if v>.6 and int((v*25))%6==0 and abs(abs(u-f)-.28)<.09: return h('#8d95aa')
    else:
        s=sash(u,v,view,NAVY,h('#dfe6f5'),-1)
        if s: return s
        if abs(u)<.06 and v>.5: return BLACK[0]
    return shade(BLACK,u)
def t_blazer(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view!='back':
        if v<.5 and abs(u-f)<.4*(1-v/.5): return WHITE[1]
        if v<.55 and .4*(1-v/.5)<=abs(u-f)<.4*(1-v/.5)+.16: return BLACK[2]
        if .18<v<.6 and abs(u-f-.5)<.07: return h('#dfe6f5')
        if v>.6 and int((v*25))%6==0 and abs(abs(u-f)-.28)<.09: return h('#8d95aa')
    return shade(BLACK,u)
def t_gradher(u,v,view,x,y):
    s=sash(u,v,view,R('#6b1424','#a02437','#c4455a'),h('#f0cf7c'),-1)
    if s: return s
    if view!='back' and v<.07 and abs(u-(.25 if view=='side' else 0))<.5: return SKIN['her'][1]
    return shade(WHITE,u)
def t_dress(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view!='back' and v<.34 and abs(u-f)<.34*(1-v/.34): return SKIN['her'][1]
    if view!='back' and .34<=v<.58 and abs(u-f)<.07: return WINE[0]
    if .68<v<.86: return WINE[0] if (x+y)%2 else WINE[1]
    if x%4==0 and v>.2: return WINE[0]
    return shade(WINE,u)
def t_polo(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view!='back':
        if v<.22 and abs(u-f)<.2*(1-v/.22): return SKIN['him'][1]
        if v<.2 and abs(u-f)<.55: return BLACK[2]
        if v<.45 and abs(u-f)<.08: return h('#d14a5a') if .3<v<.37 else h('#aab2c8')
    return shade(BLACK,u)
def t_shirt(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view!='back':
        if v<.85 and abs(u-f)<(.13 if v>.12 else .17): return BLACK[1] if v>.05 else BLACK[0]
        if v<.16 and abs(u-f)<.55: return WHITE[2] if (abs(u-f)<.45) else WHITE[0]
    return shade(R('#a3add2','#dde3f6','#ffffff'),u)
def t_knit(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view=='back':   # backpack
        if abs(u)<.72 and .1<v<.95:
            return h('#0f1019') if abs(u)>.6 or v>.88 or abs(v-.55)<.03 else (h('#3a3f58') if u<.0 else h('#2a2d42'))
        return shade(KNIT,u)
    if v<.1 and abs(u-f)<.6: return KNIT[2]
    if v<.62 and abs(u-f)<.08: return h('#b9bfd2')
    if abs(u-f-.52)<.12 or abs(u-f+.55)<.12: return BLACK[0] if v<.8 else shade(KNIT,u)
    if x%3==0: return KNIT[0]
    return shade(KNIT,u)
def t_hoodie(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view=='back':
        if v<.34 and abs(u)<.75*(1-v*1.3): return HOOD[0] if v>.24 or abs(u)>.55 else HOOD[2]
        return shade(HOOD,u)
    if v<.14 and abs(u-f)<.3: return WHITE[2]
    if v<.24 and abs(u-f)<.8: return HOOD[2] if (abs(u-f)<.62) else HOOD[0]
    if abs(u-f)<.08: return h('#777486')
    if abs(abs(u-f)-.3)<.06 and v<.5: return WHITE[1]
    return shade(HOOD,u)
def t_parka(r,z):
    def f(u,v,view,x,y):
        c=.25 if view=='side' else 0
        if view!='back':
            if v<.16: return r[2] if abs(u-c)<.7 else r[0]
            if abs(u-c)<.08: return h(z)
            if .62<v<.67 and abs(u-c)>.35: return r[0]
        if abs(v-.45)<.02: return r[0]
        return shade(r,u)
    return f
def t_knight(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if abs(v-.62)<.04 or abs(v-.86)<.03: return STEEL[0]
    if view!='back' and .15<v<.55 and abs(u-f)<.5:
        a,b=(u-f)*4.2,(v-.3)*7        # little heart crest
        if (a*a+b*b*1.0-1.4*abs(a)-.6)<0 and b>-1.2 and b<1.9-abs(a): return h('#7fb7ff')
    return shade(STEEL,u)
def t_space(u,v,view,x,y):
    f=.25 if view=='side' else 0
    if view!='back' and .3<v<.62 and abs(u-f)<.42: return [h('#5f9bff'),h('#ffd66b'),h('#8ff0d8'),h('#3b4a78')][(x//2+y//2)%4] if .36<v<.56 and abs(u-f)<.32 else h('#8a97bd')
    if abs(v-.8)<.05: return h('#5f8fe0')
    return shade(SUIT,u)
def t_tee(u,v,view,x,y):
    if view!='back' and v<.08 and abs(u-(.25 if view=='side' else 0))<.45: return SKIN['her'][1]
    if v>.9: return JEAN[1]
    return shade(R('#aab6da','#e8edfa','#ffffff'),u)

O={ # torso fn, sleeve ramp, sleeve frac of forearm, leg ramp, shoe ramp, extras
'him':{
 'casual':dict(t=t_plain(NAVY,NAVY[2:]+NAVY[2:]),s=NAVY,cuff=.45,leg=BLACK,shoe=SHOE),
 'grad':dict(t=t_gradhim,s=BLACK,cuff=.9,leg=BLACK,shoe=SHOE,ep=1),
 'blazer':dict(t=t_blazer,s=BLACK,cuff=.9,leg=BLACK,shoe=SHOE),
 'polo':dict(t=t_polo,s=BLACK,cuff=.95,leg=BLACK,shoe=SHOE),
 'knit':dict(t=t_knit,s=KNIT,cuff=.95,leg=BLACK,shoe=SHOE),
 'winter':dict(t=t_parka(PARKA,'#8d95aa'),s=PARKA,cuff=1,leg=BLACK,shoe=R('#1a1c28','#3a3f55','#7f88a6'),coat=9,fat=1,glove=R('#101119','#23253a','#3a3f55'),hat=1),
 'knight':dict(t=t_knight,s=STEEL,cuff=1,leg=STEEL,shoe=STEEL,coat=5,fat=.6,glove=STEEL),
 'space':dict(t=t_space,s=SUIT,cuff=1,leg=SUIT,shoe=R('#4d5d8e','#7f92c4','#b8c8ee'),coat=3,fat=1.6,glove=R('#4d5d8e','#7f92c4','#b8c8ee')),
},'her':{
 'dress':dict(t=t_dress,s=WINE,cuff=.8,puff=1,leg=SKIN['her'],shoe=SHOE,skirt=(17,10.5,WINE)),
 'grad':dict(t=t_gradher,s=WHITE,cuff=.55,leg=SKIN['her'],shoe=WHITE,skirt=(25,13.5,WHITE)),
 'shirt':dict(t=t_shirt,s=R('#a3add2','#dde3f6','#ffffff'),cuff=.35,leg=BLACK,shoe=SHOE),
 'tee':dict(t=t_tee,s=R('#aab6da','#e8edfa','#ffffff'),cuff=-.4,leg=JEAN,shoe=WHITE),
 'hoodie':dict(t=t_hoodie,s=HOOD,cuff=.95,leg=JEAN,shoe=WHITE,coat=2,fat=.5),
 'winter':dict(t=t_parka(BEIGE,'#3b3440'),s=BEIGE,cuff=1,leg=BLACK,shoe=R('#8e99bd','#dbe3f5','#ffffff'),coat=11,fat=1,glove=GREY,hat=1),
}}
DIM={'him':dict(th=18,sh=18,to=27,ua=13,fa=12,sw=8.6,hw=6.3,wa=6.6),'her':dict(th=16.5,sh=17,to=24,ua=11.5,fa=11,sw=6.9,hw=6.3,wa=5.2)}

def body(ch,outfit,p):
    """p: view,hip(dx,dy),lean,hN,hF (hand rel. to shoulder),fN,fF (foot x, lift),knee bends, sway, props"""
    D,o,v=DIM[ch],O[ch][outfit],p.get('view','side'); fat=o.get('fat',0)
    U,V=new(),new(); LT=(.5,-.85)
    sit=p.get('sit',0)
    hx,hy=GX+p.get('hip',(0,0))[0], math.floor(GY-2.4-(D['th']+D['sh'])+p.get('hip',(0,0))[1]+.5)
    lean=p.get('lean',0); sx,sy=hx+lean,hy-D['to']
    side=v=='side'
    so=(4.6,3.6) if side else (D['sw']-.6,D['sw']-.6)
    hipo=(1.6,1.8) if side else (3.4,3.4)
    legr=o['leg']; bare=legr is SKIN['her']
    r1,r2=(3.1,2.1) if bare else (4.1+fat*.3,3.1+fat*.4)
    def leg(b,sg,ft,kb,far):
        a=(hx+sg*hipo[0],hy); t=(GX+ft[0],GY-3-ft[1])
        k,t=ik(a,t,D['th'],D['sh'],kb)
        rr=[legr[0],legr[0],legr[1]] if far else legr
        limb(b,a,k,r1,r1-.7,rr,LT);limb(b,k,t,r1-.7,r2,rr,LT)
        s=o['shoe'];s=[s[0],s[0],s[1]] if far else s
        if side:
            ang=math.radians(ft[2] if len(ft)>2 else 0)
            toe=(t[0]+5.2*math.cos(ang),t[1]+1.2+5.2*math.sin(ang))
            limb(b,(t[0]-.6,t[1]+1),toe,2.1+fat*.4,1.6+fat*.4,s,LT)
            if p.get('skate'): 
                for i in range(-3,9): px(b,t[0]+i*math.cos(ang),t[1]+4+i*math.sin(ang),h('#dcebff'))
        else:
            limb(b,(t[0],t[1]),(t[0]+sg*.6,t[1]+1.6),2.4+fat*.4,2.6+fat*.4,s,LT)
        return k
    def arm(b,sg,tg,eb,far):
        a=(sx+sg*so[0]*1.0,sy+3.2); t=(sx+sg*so[0]+tg[0],sy+3.2+tg[1])
        e,t=ik(a,t,D['ua'],D['fa'],eb); s=o['s']; s=[s[0],s[0],s[1]] if far and side else s
        sk=o.get('glove') or SKIN[ch]; sk=[sk[0],sk[0],sk[1]] if far and side else sk
        rr=2.9+fat*.6
        if o['cuff']<0:
            limb(b,a,e,2.3,2,sk,LT);limb(b,e,t,2,1.6,sk,LT);m=(a[0]+(e[0]-a[0])*.6,a[1]+(e[1]-a[1])*.6);limb(b,a,m,rr,rr+.2,s,LT)
        else:
            limb(b,e,t,1.9,1.6,sk,LT); limb(b,a,e,rr,rr-.4,s,LT)
            m=(e[0]+(t[0]-e[0])*o['cuff'],e[1]+(t[1]-e[1])*o['cuff'])
            limb(b,e,m,rr-.4,rr-.7 if not o.get('puff') else rr+.5,s,LT)
            if ch=='him' and outfit in('grad','blazer') or outfit=='shirt': limb(b,m,m,1.9,1.9,WHITE,LT)
        limb(b,t,t,2.0+fat*.3,2.0+fat*.3,sk,LT)
        return t
    fN,fF=p.get('fN',(-3,0)),p.get('fF',(3,0))
    kn=p.get('kN',-1 if side else 0.35),p.get('kF',-1 if side else -.35)
    hN,hF=p.get('hN',(-1,D['ua']+D['fa']-.6)),p.get('hF',(1,D['ua']+D['fa']-.6)); eN,eF=p.get('eN',1 if side else 1),p.get('eF',1 if side else -1)
    # far limbs
    tF=None
    if side or p.get('farBack'): tF=arm(U,1,hF,eF,True); 
    if p.get('propF') and tF: p['propF'](U,tF)
    k2=leg(U,1,fF,kn[1],side); k1=leg(U,-1,fN,kn[0],False)
    # skirt
    if 'skirt' in o:
        ln,wd,rm=o['skirt']; sw=p.get('sway',0); top=hy-4
        if sit: ln=8
        for i in range(int(ln)+5):
            f=i/(ln+4); wv=(1-math.cos(f*math.pi))/2
            c=hx+sw*f*f; w=5.8+(wd-5.8)*f*(.8+.2*wv)
            if sit: c=hx+i*.2;w=7
            for x in range(int(round(c-w)),int(round(c+w))+1):
                u=(x-c)/w; fold=math.sin(u*9+sw*.5+f*1.2)
                col=rm[0] if fold<-.55 or u<-.8 else rm[2] if fold>.62 and u>-.5 else rm[1]
                if i>=ln+3: col=rm[0]
                if outfit=='grad' and i==int(ln)+3: col=rm[1]
                px(U,x,top+i,col)
        if sit:
            for a_,k in ((( hx-1,hy),k1),((hx+1,hy),k2)): limb(U,a_,(a_[0]+(k[0]-a_[0])*.8,a_[1]+(k[1]-a_[1])*.8),4.4,4,rm)
    # torso
    ext=o.get('coat',0); n=D['to']+(0 if sit else ext)
    for i in range(int(n)+1):
        vv=i/D['to']; vv1=min(vv,1); y=sy+i
        w=D['sw']+(D['wa']-D['sw'])*min(vv1/.62,1) if vv1<.62 else D['wa']+(D['hw']-D['wa'])*(vv1-.62)/.38
        if vv1<.1: w-= (0.1-vv1)*22
        if fat: w=max(w,D['sw']-.8)+fat*.9+(vv>1)*(vv-1)*4
        if side: w*=.9
        c=hx+lean*(1-vv1)
        for x in range(int(math.ceil(c-w)),int(math.floor(c+w))+1):
            px(U,x,y,o['t']((x-c)/w if v!='back' else -(x-c)/w,vv,v,x,int(y)))
    if o.get('ep') and v!='back':  # silver shoulder cords
        bx=sx+(-so[0]-1 if side else D['sw']-3)
        for j in range(3):
            for a in range(0,13): 
                q=a/12*math.pi; px(U,bx+1.5+ (4+j*.9)*(1-math.cos(q))/2*1.2-1,sy+3+(3+j*2.6)*math.sin(q),h('#d5dcec') if a%2 else h('#8f9ab8'))
        limb(U,(bx-1,sy+2),(bx+3,sy+1.4),1.2,1.2,R('#8f9ab8','#cfd7e8','#ffffff'))
    # neck
    limb(U,(sx+(1 if side else 0),sy+1),(sx+(1.6 if side else 0),sy-3),2.6,2.6,[SKIN[ch][0]]*2+[SKIN[ch][1]] if outfit not in('casual','knit','space') else O[ch][outfit]['s'])
    tgt=V if not p.get('armsUnder') else U
    if not side and not p.get('farBack') and not p.get('hideF'): 
        tF=arm(tgt,1,hF,eF,False)
        if p.get('propF'): p['propF'](tgt,tF)
    if p.get('propN0'): p['propN0'](tgt,(sx,sy))
    tN=None if p.get('hideN') else arm(tgt,-1,hN,eN,False)
    if p.get('propN'): p['propN'](tgt,tN)
    hd=p.get('head',(0,0))
    return outline(U),outline(V),(int(round(sx+(1 if side else 0)+hd[0])),int(round(sy+hd[1])))

# ---------- heads (44x50 cells; anchor = base of neck) ----------
HW,HH,HX,HY=48,52,23,38
EXPR=['neutral','blink','smile','laugh','blush','talk','sad','nervous','down','lookback']
def head(ch,view,expr,sway=0,hat=False,style=''):
    b=new(HW,HH); S,Hh=SKIN[ch],HAIR[ch]; him=ch=='him'; s=sway
    ink=h('#1b1420') if him else h('#33201f')
    if view=='back':
        if him:
            poly(b,[(13,26),(12,18),(14,11),(19,7),(27,7),(32,11),(34,18),(33,26),(30,32),(16,32)],Hh[1])
            for x in (12,33): px(b,x,25,S[1]);px(b,x,26,S[1]);px(b,x,27,S[0])
            poly(b,[(18,32),(28,32),(27,35),(19,35)],S[0])
            for x0,y0,n in((17,12,7),(21,10,9),(26,11,8),(30,14,7),(15,18,6),(23,20,8)): 
                for i in range(n): px(b,x0+i*.25*(1 if x0>22 else -1),y0+i,Hh[2] if i<n*.6 else Hh[0])
        else:
            poly(b,[(11,28),(11,18),(14,11),(19,7),(27,7),(32,11),(35,18),(35,28),(36+s,39),(33+s,43),(23+s,44),(13+s,43),(10+s,39)],Hh[1])
            for x0 in range(13,35,3):
                for i in range(26): 
                    y=14+i+abs(x0-23)*.3; px(b,x0+(x0-23)*i*.012+s*i/26,y,Hh[2] if (i+x0)%9<4 and i<14 else Hh[0] if x0%2 else Hh[1])
    else:
        sd=view=='side'; o=0 if sd else -3   # feature shift
        if not him: # back hair mass
            poly(b,[(12,16),(11,28),(10+s,38),(12+s,43),(18+s,42),(19,30)],Hh[0])
            if sd: poly(b,[(31,16),(34,28),(34+s,37),(31+s,40),(28,32)],Hh[0])
            else: poly(b,[(34,16),(35,28),(36+s,38),(34+s,43),(28+s,42),(27,30)],Hh[0])
        # face
        if sd: F=[(14,16),(14,27),(16,31),(19,34),(22,36),(26,36),(29,34),(31,29),(32,25),(31,16),(27,12),(18,12)]
        else: F=[(13,16),(13,27),(15,31),(19,35),(23,36),(27,35),(31,31),(33,27),(33,16),(28,12),(18,12)]
        if him: F=[(x,y+(1 if y>=34 else 0)) for x,y in F]
        poly(b,F,S[1])
        # shading: jaw + back cheek, light on front
        for x,y in ([(15,27),(15,28),(16,29),(16,30),(17,31),(18,32),(19,33),(20,33),(21,34),(22,35),(23,35)] if sd else [(14,28),(15,30),(16,31),(17,32),(18,33),(19,34),(20,34),(26,34),(27,34),(28,33),(29,32),(30,31),(31,30),(32,28)]): px(b,x,y,S[0])
        for x in range(23+o//2,29+o//2): px(b,x,19,S[2])
        for y in (26,27): px(b,(29 if sd else 30),y,S[2]); px(b,(28 if sd else 29),y,S[2])
        # ears
        if him:
            for (x,y,c) in ((14,23,1),(13,24,1),(13,25,1),(13,26,1),(14,27,0),(14,25,0)): px(b,x,y,S[c])
            if not sd: 
                for (x,y,c) in ((33,23,1),(34,24,1),(34,25,1),(34,26,1),(33,27,0)): px(b,x,y,S[c])
        # eyes / brows
        ex=(19,27) if sd else (17,27); y=23
        closed=expr in('blink','laugh'); dn=1 if expr=='down' else 0
        for i,x in enumerate(ex):
            w=3 if (i==0 or not sd) else 3
            if expr=='laugh':
                for q,yy in((0,24),(1,23),(2,24)) : px(b,x+q,yy,ink)
            elif expr=='blink':
                for q in range(w): px(b,x+q,25,ink)
            else:
                for q in range(-0,w): px(b,x+q,y+dn,ink)
                if not him: px(b,x-1 if i==0 else x+w,y+dn+(0 if i else 0),ink)
                lk=1 if sd else 0
                if expr=='lookback': lk=-1
                for q in range(w): px(b,x+q,y+1+dn,h('#f4f1f2'))
                for yy in ((1,2) if not dn else (1,)):
                    for q in (0,1): px(b,x+q+(lk if lk>0 else 0)+(0 if lk or i==1 else 1),y+yy+dn,h('#2b1c1f') if him else h('#4a2c25'))
                px(b,x+(1 if lk>0 else 0)+(0 if lk or i==1 else 1),y+1+dn,h('#c9d4ee'))
            by=20 if him else 20; bc=Hh[0] if him else Hh[1]
            if expr in('sad','nervous'): pts=[(0,by+ (1 if i==0 else 0)),(1,by),(2,by),(3,by+(0 if i==0 else 1))]
            else: pts=[(0,by),(1,by),(2,by),(3,by)] if expr!='laugh' else [(0,by-1),(1,by-1),(2,by-1),(3,by-1)]
            for q,yy in pts: px(b,x+q-(0 if i else 1),yy,bc)
            if him: px(b,x+1,by+ (0 if expr!='laugh' else -1),bc); 
        # nose
        nx=25 if sd else 23
        px(b,nx,27,S[0]);px(b,nx+1,27,S[0]) ; px(b,nx,25,S[2])
        # mouth
        mx=22 if sd else 21; lip=h('#a5543f') if him else h('#c65b5f')
        if expr in('smile','blush'): m=[(0,30),(1,31),(2,31),(3,31),(4,30)]
        elif expr=='laugh':
            m=[]; 
            for q in range(5): px(b,mx+q,30,h('#ffffff')); 
            for q in range(1,4): px(b,mx+q,31,h('#8c2f3a')); px(b,mx+q,32,lip)
            px(b,mx,31,lip);px(b,mx+4,31,lip)
        elif expr=='talk': 
            m=[(1,30),(2,30),(3,30)]
            for q in (1,2,3): px(b,mx+q,31,h('#7a2832'))
            px(b,mx+2,32,lip)
        elif expr=='sad': m=[(0,32),(1,31),(2,31),(3,31),(4,32)]
        elif expr=='nervous': m=[(0,31),(1,30),(2,31),(3,30),(4,31)]
        else: m=[(0,31),(1,31),(2,31),(3,31)]
        for q,yy in m: px(b,mx+q,yy,lip)
        if expr in('blush','laugh','nervous') or (not him):
            c=h('#e8806a') if him else h('#f29a92')
            if not him and expr not in('blush','laugh','nervous'): c=h('#f5b09f')
            for x0 in ((18,28) if sd else (15,28)):
                for q in range(3): px(b,x0+q,28,c)
                if expr in('blush','nervous'): px(b,x0,27,c);px(b,x0+2,27,c)
        # front hair
        if him:
            if sd:
                poly(b,[(13,24),(11,20),(11,14),(14,9),(19,6),(26,6),(31,8),(34,13),(33,20),(31,17),(29,15),(26,13),(24,16),(21,19),(17,20),(16,23),(15,25)],Hh[1])
                st=((15,11,5),(18,8,8),(22,8,7),(27,8,6),(31,11,6)); 
            else:
                poly(b,[(13,24),(12,20),(11,14),(14,9),(19,6),(27,6),(32,9),(35,14),(34,20),(33,24),(32,20),(29,19),(25,15),(23,12),(21,15),(18,18),(15,19),(14,24)],Hh[1])
                st=((15,11,6),(18,8,7),(22,7,4),(26,8,7),(31,11,6))
            for x0,y0,n in st:
                for i in range(n): 
                    dx=(-.45 if x0<24 else .45)*i; px(b,x0+dx,y0+i,Hh[2] if 0<i<n-2 else Hh[0])
            for x,y in ((17,5),(21,5),(12,11),(29,6),(33,10),(24,5)): px(b,x+(s if y<7 else 0),y,Hh[1])
        else:
            if sd: 
                poly(b,[(24,10),(20,13),(17,18),(16,25),(16,33),(15+s,41),(10+s,40),(10,28),(11,17),(14,10),(19,6),(26,6),(31,9),(34,15),(35,24),(34+s,34),(32+s,36),(32,26),(31,18),(28,12)],Hh[1])
                st=((13,14,22),(16,11,15),(20,8,8),(28,8,6),(33,16,14))
            else:
                poly(b,[(23,10),(19,13),(16,18),(15,26),(15,34),(16+s,41),(10+s,41),(10,28),(11,17),(14,10),(19,6),(27,6),(32,10),(35,17),(36,28),(36+s,41),(30+s,41),(31,34),(31,26),(30,18),(27,13)],Hh[1])
                st=((13,15,22),(16,11,12),(20,8,6),(26,8,7),(31,12,10),(34,17,20))
            for x0,y0,n in st:
                for i in range(n):
                    dx=(-.12 if x0<24 else .1)*i+(s*i/22 if y0+i>25 else 0); px(b,x0+dx,y0+i,Hh[2] if n*.15<i<n*.55 else Hh[0])
            px(b,16,31,WHITE[2]); px(b,16,32,h('#c9d4ee'))   # pearl earring
            if not sd: px(b,31,31,WHITE[2])
            if style=='grad':
                for i in range(5): px(b,11+i+s,41+(i%2),Hh[0]); px(b,9+(i%2)+s,33+i*2,Hh[1])
                for q in range(4): px(b,13+q,16-q,h('#bcd4ff'))
    if hat:
        g=R('#12131b','#23252f','#3d414f') if him else R('#4c4e5a','#74767f','#a1a3ad')
        top=[(11,17),(11,12),(14,6),(19,3),(27,3),(32,6),(34,12),(35,17)]
        poly(b,top,g[1]); poly(b,[(10,14),(35,14),(35,18),(10,18)],g[1])
        for x in range(10,36):
            px(b,x,14,g[0]); px(b,x,18,g[0])
            if x%2: 
                for yy in (15,16,17): px(b,x,yy,g[2] if x%4==1 else g[0])
        for x0 in (15,19,23,27,31):
            for i in range(8): 
                if 5+i<14: px(b,x0+(x0-23)*.03*i,5+i+abs(x0-23)*.25,g[2] if x0>21 else g[0])
        if him and view!='back': 
            for q in range(3): px(b,(26 if view=='side' else 22)+q,16,WHITE[1])
    return outline(b)
