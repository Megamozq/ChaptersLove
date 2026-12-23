"""Bakes every character sprite sheet + src/data/sheets.json"""
from rig import *
from PIL import Image
import json,os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../src/assets/characters/')
S=math.sin;C=math.cos;TAU=math.tau
# ---- props ----
def rect(b,x,y,w,hh,c):
    for j in range(hh):
        for i in range(w): px(b,x+i,y+j,c)
def phone(b,t):
    rect(b,t[0]-1,t[1]-6,4,7,h('#2c4f86')); rect(b,t[0]-2,t[1]-5,1,5,h('#cfe6ff'))
def cup(b,t):
    rect(b,t[0]-2,t[1]-5,6,6,h('#f4f6ff')); rect(b,t[0]+3,t[1]-5,1,6,h('#b8c4e4')); rect(b,t[0]-2,t[1]-3,6,1,h('#6f9be0')); px(b,t[0]+4,t[1]-3,h('#e4eaff'));px(b,t[0]+5,t[1]-2,h('#e4eaff'));px(b,t[0]+4,t[1]-1,h('#e4eaff'))
def togo(b,t):
    rect(b,t[0]-2,t[1]-6,5,8,h('#4a4c57')); rect(b,t[0]-2,t[1]-3,5,3,h('#b99a72')); rect(b,t[0]-3,t[1]-7,7,1,h('#22232c'))
BL=R('#3f63b8','#7fa8ee','#cfe2ff')
def hyd(b,x,y,r=5,ramp=BL):
    import random; rn=random.Random(int(r*7))
    for j in range(-r,r+1):
        for i in range(-r,r+1):
            if i*i+j*j<=r*r+1: px(b,x+i,y+j,ramp[0] if (i+j>r*.7) else ramp[2] if (i*2+j)%5==0 and i+j<r*.4 else ramp[1])
    for k in range(r): 
        i,j=rn.randint(-r+1,r-1),rn.randint(-r+1,r-1)
        if i*i+j*j<r*r: px(b,x+i,y+j,h('#ffffff'))
def flower(b,t):
    for i in range(9): px(b,t[0]+i*.25,t[1]-i+3,h('#3f7f6a'))
    px(b,t[0]+3,t[1]-3,h('#5fae8d'));px(b,t[0]+4,t[1]-4,h('#5fae8d'))
    hyd(b,t[0]+2,t[1]-10,5)
def bouquet(b,t):
    poly(b,[(t[0]-7,t[1]-5),(t[0]+7,t[1]-5),(t[0]+1,t[1]+9),(t[0]-1,t[1]+9)],h('#e8eefc')); poly(b,[(t[0]+1,t[1]-4),(t[0]+7,t[1]-5),(t[0]+1,t[1]+9)],h('#b4c2e6'))
    hyd(b,t[0]-5,t[1]-8,5);hyd(b,t[0]+5,t[1]-8,5,R('#9fb2dc','#e6eeff','#ffffff'));hyd(b,t[0],t[1]-12,5,R('#5b83d6','#a8c8fb','#e8f2ff'))
def sword(a):
    def f(b,t):
        dx,dy=C(a),S(a)
        for i in range(-3,19):
            for k in (-1,0,1):
                c=h('#5a4632') if i<1 else h('#dfe9fb') if k<0 else h('#9fc4ff') if k==0 else h('#6d80ad')
                if i>15 and k: continue
                px(b,t[0]+dx*i-dy*k,t[1]+dy*i+dx*k,c)
        for k in range(-4,5): px(b,t[0]+dx*1.5-dy*k,t[1]+dy*1.5+dx*k,h('#ffd66b'))
    return f
# ---- poses ----
def L(ch): return DIM[ch]['ua']+DIM[ch]['fa']-.6
def idle(ch,**k):
    l=L(ch); return [dict(head=(0,1 if i in(3,4,5) else 0),hN=(-1,l-(.6 if i in(3,4,5) else 0)),hF=(1,l),sway=1.4*S(TAU*i/8),**k) for i in range(8)]
def walk(ch,A=9,lift=5,arm=7,lean=1,n=8,hipd=1.4,**k):
    o=[]; l=L(ch)
    for i in range(n):
        def ft(p):
            p%=1
            return (A-4*A*p,0,0) if p<.5 else (-A+4*A*(p-.5),lift*S((p-.5)*TAU),18 if p<.75 else -14)
        p=i/n; a=C(TAU*p)
        o.append(dict(fN=ft(p),fF=ft(p+.5),hip=(0,hipd*abs(C(TAU*p))),lean=lean,hN=(-a*arm,l-1.5),hF=(a*arm,l-1.5),sway=-2-1.5*S(TAU*p*2),**k))
    return o
def run(ch):
    o=walk(ch,14,11,0,6,8,2.5)
    for i,q in enumerate(o):
        a=C(TAU*i/8); q['hN']=(4-a*10,10-abs(a)*2);q['hF']=(4+a*10,10-abs(a)*2);q['hip']=(0,3-4*abs(S(TAU*i/8)));q['sway']=-6
    return o
def backwalk(ch,**k):
    o=[];l=L(ch)
    for i in range(8):
        a=S(TAU*i/8); q=dict(view='back',fN=(-3,max(0,a)*5),fF=(3,max(0,-a)*5),hip=(a*.8,.8*abs(C(TAU*i/8))),hN=(-1-a,l-1-max(0,a)),hF=(1-a,l-1-max(0,-a)),sway=a*2)
        q.update({m:(v[i] if isinstance(v,list) else v) for m,v in k.items()}); o.append(q)
    return o
def sit(ch,**k):
    d=dict(sit=1,hip=(0,16),fN=(15,0),fF=(18,0),hN=(12,12),hF=(13,11)); d.update(k); return d
def texting(ch):
    o=[]
    for i in range(8):
        a=[0,1,0,-1,1,0,-1,0][i]
        o.append(sit(ch,hN=(12+(a>0),8-(a>0)),hF=(9,8+(a<0)),propF=phone,head=(1,1 if i%4>1 else 0),lean=-1))
    return o
def phoneup(ch): return [sit(ch,hN=(6,15),hF=(9,4-(i in(1,2))),propF=phone,head=(0,0),lean=-2) for i in range(4)]
def coffee(ch):
    talk=[sit(ch,hN=(12+2*S(TAU*i/8),6+3*C(TAU*i/8)),hF=(14,13),lean=2,head=(0,int(i%4>1))) for i in range(8)]
    listen=[sit(ch,hN=(13,14),hF=(15,13),lean=3,head=(1,int(i in(3,4,5)))) for i in range(8)]
    laugh=[sit(ch,hN=(10,12),hF=(14,13),lean=-1+(i%2),head=(-1+(i%2),i%2)) for i in range(8)]
    path=[(15,13),(15,10),(13,3),(9,-3),(8,-5),(8,-5),(9,-3),(14,6),(15,13)]
    drink=[sit(ch,hN=q,hF=(15,13),lean=1,head=(-1 if 2<i<7 else 0,0),propN=cup) for i,q in enumerate(path)]
    return dict(talk=talk,listen=listen,laughsit=laugh,drink=drink)
def skate(ch,hold=0):
    o=[];l=L(ch)
    for i in range(12):
        p=i/12
        def ft(p):
            p%=1
            if p<.45: return (5-6*p/.45,0,0)
            if p<.75: q=(p-.45)/.3; return (-1-15*q,1.5*q+4*q*q,10+30*q)
            q=(p-.75)/.25; return (-16+21*q,5.5*(1-q)+2*S(math.pi*q),40*(1-q))
        a=C(TAU*p); q=dict(skate=1,lean=6,hip=(0,4+S(TAU*2*p)),fN=ft(p),fF=ft(p+.5),hN=(2-a*9,l-6),hF=(2+a*9,l-6),sway=-3)
        if hold and ch=='him': q['hF']=(17,10+S(TAU*p));
        if hold and ch=='her': q['hN']=(-15,5+S(TAU*p)); q['eN']=-1
        o.append(q)
    return o
def glide(ch,hold=0):
    l=L(ch); o=[]
    for i in range(8):
        a=S(TAU*i/8); q=dict(skate=1,lean=3+a,hip=(0,2),fN=(-3-a,0),fF=(4+a,0),hN=(-6,l-5+a),hF=(8,l-6-a),head=(0,int(a>0)))
        if hold and ch=='him': q['hF']=(17,10+a)
        if hold and ch=='her': q['hN']=(-15,5+a); q['eN']=-1
        o.append(q)
    return o
def wobble(ch):
    o=[]
    for i in range(12):
        a=S(TAU*i/6); q=dict(skate=1,lean=a*7,hip=(-a*3,4+abs(a)*3),fN=(-5-5*a,abs(a)*2*(a<0),-10*a),fF=(5+5*a,0,8*a),hN=(-14,-6+a*9),hF=(14,-4-a*9),eN=-1,eF=1 if a>-.3 else 1,head=(a*2,0)); o.append(q)
    return o
def helps(ch): return [dict(skate=1,lean=4,hip=(0,3),fN=(-6,0),fF=(5,0),hN=(19,7+S(TAU*i/8)),hF=(18,4+S(TAU*i/8)),head=(1,i//4%2)) for i in range(8)]
def helped(ch): return [dict(skate=1,lean=-2+S(TAU*i/8),hip=(-1,3),fN=(-3,0),fF=(5,0),hN=(17,3+S(TAU*i/8)),hF=(16,0+S(TAU*i/8)),head=(0,i//4%2)) for i in range(8)]
def waltz(ch):
    him=ch=='him'; o={}
    steps=[((-4,0),(4,0),0),((-1,3),(3,0),-1),((3,0),(-3,0),-1.6),((0,0),(3,2),-.6)]
    up=0 if him else -5
    side=[];fr=[];bk=[]
    for i,(a,b,bob) in enumerate(steps):
        sw=[3,1.5,-2,-1][i]
        side.append(dict(fN=a,fF=b,hip=(0,bob),lean=1,hN=((17,10) if him else (15,-1)),hF=((15,-3+up*.6)),sway=sw*1.6,head=(0,0)))
        f1=(-3-(i==0)*3,(i==1)*4);f2=(3+(i==0)*3,(i==3)*4)
        base=dict(fN=f1,fF=f2,hip=(0,bob),sway=[-4,-1,3,1][i])
        if him:
            bk.append(dict(base,view='back',hN=(-18,-1),eN=-1,hF=(3,9),farBack=1))
            fr.append(dict(base,view='front',hF=(18,-1),eF=1,hN=(5,10),armsUnder=1))
        else:
            fr.append(dict(base,view='front',hN=(-18,-6),hF=(2,3),armsUnder=1))
            bk.append(dict(base,view='back',hF=(18,-6),hideN=1))
    return dict(wside=side,wfront=fr,wback=bk)
def hold(ch,view):
    l=L(ch); o=[]
    for i in range(8):
        up=i in(3,4,5); q=dict(view=view,head=(0,int(up)),sway=1.6*S(TAU*i/8),hN=(-1,l),hF=(1,l))
        if ch=='him': q['hF']=(8,22.5);q['eF']=1
        else: q['hN']=(-10,17.5);q['eN']=-1
        o.append(q)
    return o
def reach(ch): return [dict(hN=(14,8+(i in(2,3))) if ch=='him' else (13,4+(i in(2,3))),hF=(15,7) if ch=='him' else (14,3),lean=1,head=(0,int(i in(3,4)))) for i in range(6)]
def happy(ch,jump=1):
    return [dict(view='front',hip=(0,j),fN=(-4,max(0,-j)),fF=(4,max(0,-j)),hN=(-12-(i%2)*2,-17),hF=(12+(i%2)*2,-17),eN=-1,eF=1,sway=j*.3) for i,j in enumerate([2,-3,-8,-10,-8,-3])]
def sad(ch): return [dict(lean=2,head=(2,2+(i in(2,3))),hN=(3,L(ch)-1),hF=(4,L(ch)-1)) for i in range(6)]
def clean(p): return p
him,her='him','her'
A={}
def add(ch,o,**an): A.setdefault((ch,o),{}).update(an)
add(him,'casual',idle=idle(him),front=idle(him,view='front'),walk=walk(him),run=run(him),holdF=hold(him,'front'),holdB=hold(him,'back'),reach=reach(him),
    text=texting(him),notice=phoneup(him),happy=happy(him),sad=sad(him),
    fidget=[dict(q,hN=(7+(i%4>1),14-(i%4>1)),hF=(4,15)) for i,q in enumerate(idle(him))],
    offer=[dict(hN=(18,15+(i in(2,3,4))),hF=(9,-5),eF=1,propN=flower,head=(0,int(i in(3,4,5))),lean=1) for i in range(8)],
    bouquet=[dict(view='front',hN=(7,13+(i in(3,4,5))),hF=(-7,13+(i in(3,4,5))),propF=bouquet,head=(0,int(i in(3,4,5)))) for i in range(8)],
    play=[dict(view='back',hN=(2+[0,1,0,-1][i%4],10),hF=(-2+[0,0,1,-1][i%4],10-(i%2)),armsUnder=1,head=([0,0,1,1,0,-1,-1,0][i],0)) for i in range(8)])
add(him,'grad',idle=idle(him),front=idle(him,view='front'),reach=reach(him),**waltz(him))
add(him,'blazer',idle=idle(him),back=idle(him,view='back'),walk=walk(him,7,4,5),front=idle(him,view='front'),offer=[dict(hN=(15,9+(i in(2,3,4))),hF=(2,24),lean=1,head=(0,int(i in(3,4,5)))) for i in range(8)])
add(him,'polo',**coffee(him))
add(him,'winter',skate=skate(him),skatehold=skate(him,1),glidehold=glide(him,1),help=helps(him),idle=idle(him),front=idle(him,view='front'),
    build=[dict(lean=9,hip=(-2,14),fN=(-13,0,30),fF=(9,0),hN=(12+3*S(TAU*i/8),10+3*C(TAU*i/8)),hF=(13-3*S(TAU*i/8),6-4*C(TAU*i/8)),head=(1,int(i%4>1))) for i in range(8)],
    present=[dict(hN=(15,8+(i in(2,3,4))),hF=(1,24),lean=1,head=(0,int(i in(3,4,5)))) for i in range(8)])
add(him,'knit',umb=walk(him,7,4,5,1,hipd=1),umbB=backwalk(him,hF=[(8,1)]*8,eF=[1]*8,farBack=1,hN=None or [(-1+S(TAU*i/8)*-1,24) for i in range(8)]),umbidle=idle(him))
for i,q in enumerate(A[(him,'knit')]['umb']): q['hN']=(17,4);q['hF']=(3,22)
for q in A[(him,'knit')]['umbidle']: q['hN']=(11,2)
add(him,'knight',idle=idle(him),run=run(him),
    kneel=[dict(hip=(-2,17),fN=(-15,0,35),fF=(8,0),hN=(13,-2+(i in(3,4,5))),hF=(14,-3+(i in(3,4,5))),lean=1,head=(0,int(i in(3,4,5)))) for i in range(8)],
    guard=[dict(lean=3,hip=(0,3+(i in(2,3,4))),fN=(-8,0),fF=(7,0),hN=(10,9),hF=(12,7),propN=sword(-.9),head=(0,0)) for i in range(6)],
    slash=[dict(lean=a,hip=(b,3),fN=(-10,0),fF=(9,0),hN=hh,hF=(8,8),propN=sword(an),eN=-1 if a<0 else 1) for a,b,hh,an in [(-3,-3,(-13,-9),-2.2),(-4,-4,(-14,-10),-2.5),(5,2,(14,-6),-1),(8,5,(18,4),.1),(9,6,(15,14),.9),(6,3,(14,12),.6)]],
    win=[dict(hN=(-12,-16-(i in(1,2,3))),hF=(1,22),eN=-1,propN=sword(-1.75),hip=(0,-(i in(1,2,3)))) for i in range(6)])
add(him,'space',float=[dict(hip=(0,-6),lean=2+S(TAU*i/8),fN=(-8+2*S(TAU*i/8),6),fF=(4-2*S(TAU*i/8),10),hN=(21+2*C(TAU*i/8),-8+3*S(TAU*i/8)),eN=1,hF=(12,2+2*C(TAU*i/8)),head=(0,0)) for i in range(8)])
add(her,'dress',idle=idle(her),front=idle(her,view='front'),walk=walk(her,8,4,6),run=run(her),holdF=hold(her,'front'),holdB=hold(her,'back'),reach=reach(her),happy=happy(her),sad=sad(her),
    tuck=[dict(hN=q,eN=-1,hF=(1,21),sway=1.4*S(TAU*i/8)) for i,q in enumerate([(-1,21),(-6,16),(-9,2),(-6,-8),(-5,-10),(-5,-9),(-5,-10),(-9,2),(-6,16),(-1,21)])])
add(her,'grad',idle=idle(her),front=idle(her,view='front'),reach=reach(her),**waltz(her))
add(her,'tee',text=texting(her),notice=phoneup(her))
add(her,'shirt',**coffee(her))
add(her,'winter',skate=skate(her),skatehold=skate(her,1),glidehold=glide(her,1),wobble=wobble(her),helped=helped(her),idle=idle(her))
add(her,'hoodie',umb=walk(her,7,4,4,1,hipd=1),umbB=backwalk(her,hN=[(-3,19)]*8))
def bake():
    os.makedirs(OUT,exist_ok=True); meta={'cell':[CW,CH],'ground':[GX,GY],'head':{'cell':[HW,HH],'anchor':[HX,HY],'exprs':EXPR,'views':['side','front','back'],'sways':[-1,0,1]},'sheets':{}}
    for (ch,o),an in A.items():
        n=max(len(v) for v in an.values()); im=Image.new('RGBA',(CW*n,CH*2*len(an))); m={}
        for r,(name,fr) in enumerate(an.items()):
            anc=[]
            for i,p in enumerate(fr):
                U,V,a=body(ch,o,p); im.paste(Image.fromarray(U),(i*CW,r*2*CH)); im.paste(Image.fromarray(V),(i*CW,(r*2+1)*CH)); anc.append(a)
            m[name]={'row':r*2,'n':len(fr),'a':anc}
        im.save(OUT+f'{ch}_{o}.png'); meta['sheets'][f'{ch}_{o}']=m
    for ch in('him','her'):
        for st,hat in(('',0),('hat',1))+((('grad',0),) if ch=='her' else ()):
            im=Image.new('RGBA',(HW*len(EXPR),HH*9))
            for vi,v in enumerate(('side','front','back')):
                for si,s in enumerate((-1,0,1)):
                    for e,x in enumerate(EXPR): im.paste(Image.fromarray(head(ch,v,x,s,hat,st)),(e*HW,(vi*3+si)*HH))
            im.save(OUT+f'{ch}_head{"_"+st if st else ""}.png')
    json.dump(meta,open(OUT+'../../data/sheets.json','w'),separators=(',',':'))
def preview(items,path,z=2,cols=12):
    W_=Image.new('RGBA',(CW*cols,CH*len(items)),(70,96,150,255))
    for r,(ch,o,name,ex) in enumerate(items):
        fr=A[(ch,o)][name]; hat=o=='winter'
        for i,p in enumerate(fr[:cols]):
            U,V,a=body(ch,o,p); hd=head(ch,p.get('view','side'),ex,0,hat,'grad' if o=='grad' else '')
            for l,pos in((U,(0,0)),(hd,(a[0]-HX,a[1]-HY)),(V,(0,0))):
                t=Image.new('RGBA',W_.size); t.paste(Image.fromarray(l),(pos[0]+i*CW,pos[1]+r*CH)); W_.alpha_composite(t)
    W_.resize((W_.width*z,W_.height*z),0).save(path)
if __name__=='__main__': os.makedirs(OUT+'../../data',exist_ok=True); bake()
