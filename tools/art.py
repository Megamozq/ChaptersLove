"""Shared pixel-painting helpers for environments and hydrangeas."""
import numpy as np, math, random, os
from PIL import Image, ImageDraw
from rig import h,R
HERE=os.path.dirname(os.path.abspath(__file__)); AS=os.path.join(HERE,'../src/assets/')
W,H=540,420     # layer size (world is 480 wide, 30px parallax margin each side)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def L(w=W,hh=H): 
    im=Image.new('RGBA',(w,hh)); d=ImageDraw.Draw(im); return im,d
def grad(im,stops,x0=0,x1=None,y0=0,y1=None,n=14):
    """dithered vertical gradient; stops=[(pos,hex),...]"""
    a=np.array(im); x1=x1 or im.width; y1=y1 or im.height
    ys=np.arange(y0,y1); t=(ys-y0)/max(1,y1-y0-1)
    th=np.tile(B4,(y1//4+2,x1//4+2))[y0:y1,x0:x1]
    q=np.clip(np.floor(t[:,None]*n+th)/n,0,1)
    P=[s[0] for s in stops]; cs=[h(s[1]) for s in stops]
    for c in range(3): a[y0:y1,x0:x1,c]=np.interp(q,P,[k[c] for k in cs])
    a[y0:y1,x0:x1,3]=255; im.paste(Image.fromarray(a))
def glow(im,x,y,rx,ry,c,amax=110,steps=5):
    a=Image.new('RGBA',im.size); d=ImageDraw.Draw(a)
    for i in range(steps):
        f=1-i/steps; d.ellipse([x-rx*f,y-ry*f,x+rx*f,y+ry*f],fill=(*h(c),int(amax*(i+1)/steps)))
    im.alpha_composite(a)
def cone(im,x,y,w0,x2,y2,w1,c,al):
    a=Image.new('RGBA',im.size); ImageDraw.Draw(a).polygon([(x-w0,y),(x+w0,y),(x2+w1,y2),(x2-w1,y2)],fill=(*h(c),al)); im.alpha_composite(a)
def shadow(im,box,al=90,c='#060a1e'):
    a=Image.new('RGBA',im.size); ImageDraw.Draw(a).ellipse(box,fill=(*h(c),al)); im.alpha_composite(a)
def noise(im,box,cols,dens,rn,w=1,hh=1):
    d=ImageDraw.Draw(im); x0,y0,x1,y1=box
    for _ in range(int((x1-x0)*(y1-y0)*dens)):
        x,y=rn.randrange(x0,x1),rn.randrange(y0,y1)
        ww,h2=rn.randint(1,w),rn.randint(1,hh); d.rectangle([x,y,x+ww-1,y+h2-1],fill=rn.choice(cols))
# ---- hydrangeas ----
HY={'deep':['#1f3a86','#3560b8','#5b8ae0','#9cc2fb'],'sky':['#2f62ae','#5a95dd','#8dc0f7','#d3ebff'],'powder':['#5a7fbf','#8fb6e6','#b9d8f8','#f0f8ff'],
    'white':['#8fa6d6','#c2d3f0','#e8f0ff','#ffffff'],'lav':['#5a5aa8','#8a8ad4','#b5b4ee','#e6e4ff']}
def floret(im,x,y,r,p,k,rot):
    d=im.load(); w,hh=im.size
    def s(xx,yy,c):
        xx,yy=int(round(xx)),int(round(yy))
        if 0<=xx<w and 0<=yy<hh: d[xx,yy]=(*h(p[c]),255)
    if r<=1:
        for a,b in((0,0),(1,0),(0,1),(1,1)): s(x+a,y+b,k)
        return
    for q in range(4):
        a=rot+q*math.pi/2; cx,cy=x+math.cos(a)*r*.62,y+math.sin(a)*r*.62; rr=r*.56
        for j in range(-r,r+1):
            for i in range(-r,r+1):
                if i*i+j*j<=rr*rr+.3: s(cx+i,cy+j,max(0,k-1) if (i+j)>rr*.55 else k)
    s(x,y,0 if k>1 else 1)
    if r>=3: s(x,y-1,min(3,k+1))
def hydrangea(r,col,seed=1,fr=None):
    """dome of four-petal florets, spaced so each blossom stays readable"""
    rn=random.Random(seed); im=Image.new('RGBA',(r*2+4,r*2+4)); p=HY[col]; c=r+1.5
    fr=fr or (1 if r<8 else 2 if r<14 else 3 if r<20 else 4 if r<28 else 5); d=ImageDraw.Draw(im)
    d.ellipse([c-r*.84,c-r*.82,c+r*.84,c+r*.84],fill=(*h(p[0]),255)); dk=tuple(int(v*.72) for v in h(p[0]))
    d.chord([c-r*.84,c-r*.82,c+r*.84,c+r*.84],25,155,fill=(*dk,255))
    pts=[]; md=fr*1.62 if fr>1 else 1.9
    for _ in range(2600):
        q=math.sqrt(rn.random())*(r-fr*.75); a=rn.random()*math.tau; x,y=q*math.cos(a),q*math.sin(a)*.97; sq=1-.3*(q/r)**2
        if all((x-u)**2+(y-v)**2>(md*sq)**2 for u,v in pts): pts.append((x,y))
    for x,y in sorted(pts,key=lambda t:-(t[0]**2+t[1]**2)):
        q=math.hypot(x,y)/r; lt=(-x*.5-y*.85)/r+.32-q*q*.2+rn.uniform(-.16,.16)
        k=0 if lt<-.5 else 1 if lt<.08 else 2 if lt<.7 else 3
        big_floret(im,c+x,c+y,fr,p,k,rn.random()*math.pi/2) if fr>=3 else floret(im,c+x,c+y,fr,p,k,rn.choice((0,math.pi/4)))
    return im
def big_floret(im,x,y,r,p,k,rot):
    d=ImageDraw.Draw(im); dk=h(p[max(0,k-1)]); 
    if k==0: dk=tuple(int(v*.75) for v in h(p[0]))
    for pas in (0,1):
        for q in range(4):
            a=rot+q*math.pi/2; cx,cy=x+math.cos(a)*r*.56,y+math.sin(a)*r*.56; rr=r*(.60 if pas==0 else .44)
            ox=.5 if pas==0 else 0
            d.ellipse([cx-rr+ox,cy-rr+ox,cx+rr+ox,cy+rr+ox],fill=dk if pas==0 else h(p[k]))
            if pas and k<3 and q in(2,3): d.point([cx-.5,cy-1],fill=h(p[k+1]))
    d.point([x,y],fill=h(p[0]) if k>1 else h(p[min(3,k+2)]))
    if r>3: d.point([x+1,y],fill=h('#fff3c9') if k>1 else h(p[2]))
def leaf(n,tone=0,flip=False,seed=0):
    g=[('#12343f','#1c5257','#2f7a70'),('#0f2a3d','#17414f','#27635f')][tone]
    im=Image.new('RGBA',(n,int(n*.62)+1)); hh=im.height; px=im.load()
    for x in range(n):
        t=x/(n-1); w=math.sin(math.pi*t**.8)*hh/2
        for y in range(hh):
            dy=y-hh/2
            if abs(dy)<=w-((x%3==0)*.5): px[x,y]=(*h(g[2] if dy<-w*.15 and (x+y)%4 else g[0] if abs(dy)<.6 or dy>w*.6 else g[1]),255)
    return im.transpose(0) if flip else im
def bush(im,x,y,w,n,rn,r=(7,11),cols=('deep','sky','powder','white','sky','white'),dark=0):
    for _ in range(int(n*2.2)):
        lf=leaf(rn.randint(9,15),dark,rn.random()<.5); im.alpha_composite(lf,(max(0,min(im.width-16,int(x+rn.uniform(-w,w)))),max(0,min(im.height-12,int(y-rn.random()**1.4*w*.62)))))
    q=[(rn.uniform(-w*.9,w*.9),rn.random()) for _ in range(n)]
    for dx,t in sorted(q,key=lambda k:-k[1]):
        rr=rn.randint(*r); top=(1-(dx/w)**2)*w*.72; f=hydrangea(rr,rn.choice(cols),rn.randrange(999))
        im.alpha_composite(f,(max(0,min(im.width-f.width,int(x+dx-rr))),max(0,min(im.height-f.height,int(y-top*t-rr*1.2)))))
# ---- trees / buildings / lamps ----
def trunk(d,x,y,ln,ang,w,rn,pts,cols,depth=0,bark=True):
    x2,y2=x+math.cos(ang)*ln,y+math.sin(ang)*ln; n=int(ln)+1
    for i in range(n+1):
        t=i/n; ww=w*(1-.32*t); cx,cy=x+(x2-x)*t,y+(y2-y)*t
        d.line([cx-ww/2,cy,cx+ww/2,cy],fill=h(cols[1])); 
        if ww>1.5: d.line([cx+ww*.12,cy,cx+ww/2,cy],fill=h(cols[0])); 
        if ww>3 and rn.random()<.4: d.point([cx-ww*.3,cy],fill=h(cols[2]))
    if depth>=3 or ln<9: pts.append((x2,y2)); return
    if depth>0: pts.append((x2,y2))
    for s in ((-1,1) if rn.random()<.75 else (-1,0,1)):
        trunk(d,x2,y2,ln*rn.uniform(.6,.78),ang+s*rn.uniform(.32,.62),w*.62,rn,pts,cols,depth+1)
def foliage(im,pts,rn,cols,r=(13,20),dens=1.0,lx=1):
    d=ImageDraw.Draw(im); blobs=[(x+rn.uniform(-5,5),y+rn.uniform(-6,3),rn.uniform(*r)) for x,y in pts]
    for x,y,q in blobs: d.ellipse([x-q*.8,y-q*.62,x+q*.8,y+q*.62],fill=h(cols[0]))
    for k in (0,1,2):
        for x,y,q in blobs:
            for _ in range(int(q*q*.34*dens*(1,.8,.36)[k])):
                a=rn.random()*math.tau; s=math.sqrt(rn.random())*q*(1.12,.95,.72)[k]
                px,py=x+math.cos(a)*s+(k*2*lx),y+math.sin(a)*s*.76-k*2.6
                w=rn.choice((1,2,2)); d.rectangle([px,py,px+w,py+rn.choice((0,1))],fill=h(cols[min(k+(rn.random()<.3),len(cols)-1)]))
def panel(im,x,y0,w,y1,rn,base,fl=17,cw=18,lit=.26,balc=(1,),glass='#16245a'):
    """Soviet panel block: seams, balconies, mixed windows"""
    d=ImageDraw.Draw(im); b=R(*base)
    d.rectangle([x,y0,x+w,y1],fill=b[1]); noise(im,(x,y0,x+w,y1),[b[0],b[1]],.05,rn,3,1)
    d.rectangle([x,y0-3,x+w,y0],fill=b[2]); d.rectangle([x,y0,x+w,y0+1],fill=b[0])
    cols=w//cw; ox=(w-cols*cw)//2
    for r in range(0,(y1-y0-8)//fl):
        yy=y0+5+r*fl; d.line([x,yy+fl-2,x+w,yy+fl-2],fill=b[0])
        for c in range(cols):
            xx=x+ox+c*cw; d.line([xx,yy-2,xx,yy+fl-2],fill=b[0])
            on=rn.random()<lit; g=rn.choice(['#ffd98a','#ffc76a','#ffe6ab','#f7b865','#a9c8ff']) if on else rn.choice([glass,'#1b2c66','#13204f'])
            isb=(c%4) in balc
            ww=cw-9 if not isb else cw-7
            d.rectangle([xx+4,yy+1,xx+4+ww,yy+9],fill=b[2]); d.rectangle([xx+5,yy+2,xx+3+ww,yy+8],fill=h(g))
            d.line([xx+4+ww//2,yy+2,xx+4+ww//2,yy+8],fill=b[2])
            if on and rn.random()<.6: 
                cc=rn.choice(['#e79a4d','#c9d8f5','#d9875a','#b9a4d8']); d.rectangle([xx+5,yy+2,xx+6,yy+8],fill=h(cc)); d.rectangle([xx+2+ww,yy+2,xx+3+ww,yy+8],fill=h(cc))
                if rn.random()<.3: d.rectangle([xx+8,yy+6,xx+9,yy+8],fill=h('#3b6b4e'))
            elif not on: d.point([xx+6,yy+3],fill=h('#4d69b5')); d.point([xx+7,yy+3],fill=h('#3a539c'))
            if isb:
                bc=rn.choice([b[2],h('#5a76b8'),h('#7f8fc4'),h('#4b64a4')]); d.rectangle([xx+2,yy+8,xx+cw-2,yy+13],fill=bc); d.line([xx+2,yy+8,xx+cw-2,yy+8],fill=b[2])
                for k in range(xx+4,xx+cw-2,3): d.line([k,yy+9,k,yy+13],fill=b[0])
def lamp(im,x,y,hh=92,dirx=1,c='#ffe2a0',glowr=26,arm=13):
    d=ImageDraw.Draw(im); m=h('#1a2344'); m2=h('#3b4a7c')
    d.rectangle([x-1,y-hh,x+1,y],fill=m); d.line([x-1,y-hh,x-1,y],fill=m2); d.rectangle([x-3,y-6,x+3,y],fill=m)
    d.line([x,y-hh,x+dirx*arm,y-hh-4],fill=m,width=2); lx=x+dirx*arm
    d.rectangle([lx-4,y-hh-6,lx+4,y-hh-4],fill=m); d.rectangle([lx-3,y-hh-3,lx+3,y-hh-2],fill=h('#fff6d8'))
    glow(im,lx,y-hh-1,glowr,glowr*.8,c,70,6)
    return lx,y-hh
def save(im,name): 
    p=AS+'backgrounds/'+name+'.png'; os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p)
