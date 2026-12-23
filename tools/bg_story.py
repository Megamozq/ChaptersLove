"""Environments for the YES story"""
from art import *
NIGHT=[(0,'#060b26'),(.3,'#0b1640'),(.52,'#16296a'),(.72,'#2c4a98')]
BLD=('#2a3a78','#3c4f94','#5d73b8'); BLD2=('#253571','#35488b','#566bb0'); FAR=('#1b2b66','#22367a','#31488f')
LEAFN=('#0c1d3a','#14324d','#1f5061','#3b7a76'); BARK=('#141833','#2b2f52','#565d8c')
def moon(im,x,y,r):
    glow(im,x,y,r*3.0,r*3.0,'#8fb8ff',34,7); d=ImageDraw.Draw(im); d.ellipse([x-r,y-r,x+r,y+r],fill=h('#e9f0ff')); 
    d.chord([x-r,y-r,x+r,y+r],20,150,fill=h('#d3e0fa'))
    for a,b,q in((-9,-6,6),(6,5,7),(-4,12,4),(11,-10,4),(-15,6,3),(2,-15,3)):
        k=r/28; d.ellipse([x+(a-q)*k,y+(b-q*.85)*k,x+(a+q)*k,y+(b+q*.85)*k],fill=h('#bccdf0')); d.ellipse([x+(a-q)*k+1,y+(b-q*.85)*k+1,x+(a+q)*k,y+(b+q*.85)*k],fill=h('#c9d8f6'))
def stars(im,rn,n,y1,x1=W):
    d=ImageDraw.Draw(im)
    for _ in range(n):
        x,y=rn.randrange(x1),int(rn.random()**1.3*y1); c=rn.choice(['#8fa8e6','#c8d8ff','#6b84c9','#ffffff']); d.point([x,y],fill=h(c))
        if rn.random()<.07: 
            for a,b in((1,0),(-1,0),(0,1),(0,-1)): d.point([x+a,y+b],fill=h('#6b84c9'))
def clouds(rn,n,y0,y1,cols,w=W):
    im,d=L(w)
    for _ in range(n):
        x,y=rn.randrange(w),rn.randrange(y0,y1); ln=rn.randint(34,80)
        for lay in range(3):
            for i in range(0,ln,5):
                q=math.sin(math.pi*i/ln)*rn.uniform(5,9)-lay*2
                if q>1:
                    for ox in(-w,0,w): d.ellipse([x+i-q*1.3+ox,y-q*.62-lay*1.6+3,x+i+q*1.3+ox,y+q*.4-lay*1.6+3],fill=(*h(cols[lay]),(120,130,120)[lay]))
        for ox in(-w,0,w): d.rectangle([x-8+ox,y+4,x+ln+8+ox,y+9],fill=(0,0,0,0))
    return im
def ground(im,rn,y,wet=1,tile=0):
    d=ImageDraw.Draw(im)
    # grass verge, sidewalk, kerb, road
    d.rectangle([0,y-22,W,y-9],fill=h('#132a46')); noise(im,(0,y-22,W,y-9),[h('#1b3b55'),h('#0f213c'),h('#25505f')],.3,rn,1,2)
    for x in range(0,W,2): 
        if rn.random()<.6: d.line([x,y-22-rn.randint(0,3),x,y-20],fill=h('#1b3b55'))
    d.rectangle([0,y-9,W,y+24],fill=h('#41528d'))
    for i,yy in enumerate((y-9,y-3,y+5,y+15)):
        d.line([0,yy,W,yy],fill=h('#32417a'))
        for x in range(-60,W+60,26): 
            sx=(270+(x-270)*(1+i*.10) if not tile else x*20/26*1.0+60)+(i%2)*13; d.line([sx,yy,(270+(sx-270)*1.07 if not tile else sx+3),yy+(6,8,10,9)[i]],fill=h('#32417a'))
    noise(im,(0,y-8,W,y+24),[h('#4a5c99'),h('#394983')],.05,rn,3,1)
    d.rectangle([0,y+24,W,y+27],fill=h('#7285c0')); d.rectangle([0,y+28,W,y+31],fill=h('#26336a'))
    grad(im,[(0,'#1d2857'),(1,'#121a40')],0,W,y+32,H)
    noise(im,(0,y+32,W,H),[h('#243067'),h('#18214d')],.05,rn,3,1)
    if wet:
        for _ in range(26):
            w=rn.randint(12,46); x,yy=(rn.randrange(W) if not tile else rn.randrange(w+1,479-w)),rn.randrange(y+38,H-4); d.ellipse([x-w,yy-w*.09,x+w,yy+w*.09],fill=h('#25377a')); d.line([x-w*.6,yy-1,x+w*.2,yy-1],fill=h('#36509b'))
def street():
    rn=random.Random(11); y=300
    sky,_=L(); grad(sky,NIGHT); stars(sky,rn,170,230); moon(sky,278,166,27); save(sky,'street/sky')
    save(clouds(rn,7,60,190,('#26407f','#3f5f a6'.replace(' ',''),'#7f9fdc')),'street/clouds')
    far,_=L(); panel(far,196,212,62,290,rn,FAR,13,14,.3); panel(far,262,226,70,290,rn,FAR,13,14,.24); panel(far,150,196,50,290,rn,FAR,13,14,.2); panel(far,330,200,60,290,rn,FAR,13,14,.25)
    glow(far,262,292,120,30,'#6f95e0',60,5); save(far,'street/far')
    mid,d=L(); panel(mid,-6,112,204,288,rn,BLD,18,20,.3,(1,)); panel(mid,336,134,212,288,rn,BLD2,18,20,.28,(2,))
    for bx in (92,440):   # entrances
        d.rectangle([bx-13,262,bx+13,288],fill=h('#2a3a78')); d.rectangle([bx-7,266,bx+7,288],fill=h('#1b2550')); d.rectangle([bx-5,268,bx+5,276],fill=h('#ffd98a')); d.rectangle([bx-17,258,bx+17,262],fill=h('#7f93d0')); glow(mid,bx,266,26,20,'#ffd98a',60,4)
    for ax in (20,60,150,370,420,500): d.line([ax,(112 if ax<220 else 134)-14,ax,(112 if ax<220 else 134)-3],fill=h('#31488f')); d.line([ax-4,(112 if ax<220 else 134)-11,ax+4,(112 if ax<220 else 134)-11],fill=h('#31488f'))
    save(mid,'street/mid')
    g,d=L(); ground(g,rn,y)
    lv,_=L(); pts_all=[]
    for x,b,s in((36,284,46),(150,282,38),(384,282,40),(500,285,48)):
        pts=[]; trunk(d,x,b,s,-math.pi/2+rn.uniform(-.08,.08),s*.2,rn,pts,BARK); foliage(lv,pts,rn,LEAFN,(12,18),1,1 if x<270 else -1)
        d.rectangle([x-s*.11,b-14,x+s*.11,b],fill=h('#8fa3d8')); 
    for x in range(170,372,1):
        if x%9 in(0,1): d.rectangle([x,272,x,283],fill=h('#2f4079'))
    d.line([170,274,372,274],fill=h('#3d5191')); d.line([170,280,372,280],fill=h('#2f4079'))
    # bench
    d.rectangle([402,272,452,274],fill=h('#6d5a6e')); d.rectangle([402,266,452,268],fill=h('#7f6b7c')); [d.rectangle([bx,266,bx+1,288],fill=h('#232d58')) for bx in(406,447)]
    bush(g,206,292,20,9,rn,(5,8)); bush(g,336,293,24,11,rn,(5,8)); bush(g,96,294,22,8,rn,(5,8)); bush(g,472,294,24,9,rn,(5,8))
    for x,dx in((178,1),(362,-1),(18,1)):
        lx,ly=lamp(g,x,292,104,dx); cone(g,lx,ly,4,lx,310,40,'#ffe2a0',22); cone(g,lx,ly,3,lx,308,24,'#ffe2a0',22)
        a=Image.new('RGBA',g.size); dd=ImageDraw.Draw(a)
        for k,al in((52,34),(38,34),(22,34)): dd.ellipse([lx-k,308-k*.24,lx+k,308+k*.24],fill=(*h('#ffe0a0'),al))
        for j in range(340,410,3): 
            w=5+((j*7)%5); dd.line([lx-w,j,lx+w,j],fill=(*h('#ffd98a'),70-int((j-340)*.7)))
        g.alpha_composite(a)
    for j in range(334,414,3):   # moon reflection on wet road
        w=rn.randint(6,17); d.line([278-w,j,278+w,j],fill=h('#6f92d8') if j%2 else h('#4b6cb8'))
    save(g,'street/ground'); save(lv,'street/leaves')
    fg,d=L(); pts=[]; trunk(d,-6,420,150,-math.pi/2+.10,26,rn,pts,('#070b20','#0c1230','#1a2350')); foliage(fg,[p for p in pts if p[1]<170],rn,('#050a1e','#08142b','#0d2238','#143146'),(18,26),1)
    pts=[]; trunk(d,548,420,150,-math.pi/2-.12,26,rn,pts,('#070b20','#0c1230','#1a2350')); foliage(fg,[p for p in pts if p[1]<170],rn,('#050a1e','#08142b','#0d2238','#143146'),(18,26),1)
    bush(fg,60,424,64,22,rn,(9,15),('deep','sky','deep','powder'),1); bush(fg,480,424,64,22,rn,(9,15),('deep','sky','deep','powder'),1); save(fg,'street/fg')
GLYPH={'S':'01111 10000 10000 01110 00001 00001 11110','H':'10001 10001 10001 11111 10001 10001 10001','A':'01110 10001 10001 11111 10001 10001 10001','K':'10001 10010 10100 11000 10100 10010 10001','R':'11110 10001 10001 11110 10100 10010 10001','I':'01110 00100 00100 00100 00100 00100 01110','M':'10001 11011 10101 10101 10001 10001 10001','U':'10001 10001 10001 10001 10001 10001 01110','N':'10001 11001 10101 10011 10001 10001 10001','V':'10001 10001 10001 10001 10001 01010 00100','E':'11111 10000 10000 11110 10000 10000 11111','T':'11111 00100 00100 00100 00100 00100 00100','Y':'10001 10001 01010 00100 00100 00100 00100'}
def overcast():
    """soft grey cloud cover that tiles every 540px"""
    rn=np.random.default_rng(12); f=np.zeros((H,W)); ys,xs=np.mgrid[0:H,0:W].astype(float)
    for nx,ny,am in((4,7,1),(9,15,.55),(18,30,.3),(45,70,.16)):
        g=rn.random((ny+2,nx)); u=xs/W*nx; v=ys/H*ny; i=np.floor(u).astype(int); j=np.floor(v).astype(int); a=u-i; c=v-j; a=a*a*(3-2*a); c=c*c*(3-2*c)
        G=lambda jj,ii:g[jj,ii%nx]; f+=am*((G(j,i)*(1-a)+G(j,i+1)*a)*(1-c)+(G(j+1,i)*(1-a)+G(j+1,i+1)*a)*c)
    f=(f-f.min())/(f.max()-f.min()); lit=np.clip(f-np.roll(f,7,0),-.2,.2); th=np.tile(B4,(H//4+1,W//4+1))[:H,:W]
    k=np.clip(np.floor((f*.62+lit*1.5+.16)*6+th),0,5).astype(int); pal=np.array([h(c) for c in('#7f8ca8','#8f9cb6','#a3afc6','#b8c3d6','#ced7e5','#e4eaf2')],np.uint8)
    im=np.zeros((H,W,4),np.uint8); im[...,:3]=pal[k]; im[...,3]=255; return Image.fromarray(im)
def university():
    """The waltz: outside Shakarim University on a cloudy day, laid out from the photo."""
    rn=random.Random(77); X=lambda v:270+(v-675)*.28; Y=lambda v:290+(v-930)*(.245 if v<930 else .28)
    save(overcast(),'university/sky')
    b,d=L(); WALL=R('#8f8d8e','#b5b0aa','#cbc6be'); BLUE=[h('#152459'),h('#20387f'),h('#3a57a8')]; GL=['#4a5872','#5d6c88','#3b4862','#7787a2','#8fa0b8']
    # neighbouring block, far right
    for x0,x1,y0 in((1080,1165,596),(1150,1420,570)):
        d.rectangle([X(x0),Y(y0),X(x1),290],fill=h('#a39f9f')); d.rectangle([X(x0),Y(y0),X(x1),Y(y0)+1],fill=h('#bdb9b6'))
        for y in range(int(Y(y0))+6,288,11):
            for x in range(int(X(x0))+4,int(X(x1))-4,9): d.rectangle([x,y,x+3,y+5],fill=h(rn.choice(GL)))
    top=lambda px:130+(px-345)*(240-130)/(935-345)     # the roofline falls away to the right
    # white rounded balconies on the left stair tower, then the blank side wall
    d.rectangle([X(105),Y(160),X(232),290],fill=h('#a9a6a5'))
    for y in range(165,930,57):
        d.rectangle([X(112),Y(y+22),X(222),Y(y+48)],fill=h('#6d7282')); d.rounded_rectangle([X(100),Y(y),X(226),Y(y+24)],3,fill=h('#dfe2e8')); d.line([X(104),Y(y+22),X(222),Y(y+22)],fill=h('#aab0c0'))
    d.polygon([(X(230),Y(152)),(X(285),Y(122)),(X(345),Y(132)),(X(345),290),(X(230),290)],fill=WALL[1])
    for x in range(int(X(232)),int(X(345)),3): d.line([x,Y(138)-(x-X(232))*.12+4,x,290],fill=h('#a8a39f'))
    d.line([(X(230),Y(152)),(X(285),Y(122)),(X(345),Y(132))],fill=WALL[2])
    # main facade
    x0,x1=int(X(345)),int(X(935))
    for x in range(x0,x1+1): d.line([x,Y(top(345+(x-x0)/.28)),x,290],fill=WALL[1])
    bays=[(362,436),(462,528),(553,617),(642,702),(726,786),(806,852)]; FL=13
    for bx0,bx1 in bays:
        xa,xb=int(round(X(bx0))),int(round(X(bx1))); t=Y(top((bx0+bx1)/2))
        d.rectangle([xa,t+3,xb,t+17],fill=WALL[2]); 
        for x in range(xa,xb+1,3): d.line([x,t+3,x,t+16],fill=h('#bdb7ae'))
        for f in range(FL):
            y=int(t+20+f*(284-t-20)/FL); d.rectangle([xa+1,y,xb-2,y+7],fill=h('#e2e4e8')); d.rectangle([xa+2,y+1,xb-3,y+6],fill=h(rn.choice(GL)))
            for x in range(xa+6,xb-3,5): d.line([x,y+1,x,y+6],fill=h('#e2e4e8'))
            if rn.random()<.5: d.line([xa+2,y+1,xb-3,y+1],fill=h('#a9b6cc'))
            if f>5 and rn.random()<.35: d.rectangle([xb-6,y+8,xb-4,y+9],fill=h('#6d6c74'))
            d.line([xa-1,y+9,xb+1,y+9],fill=h('#a39e99'))
    for v,w in((345,4),(437,2),(449,2),(530,2),(542,2),(619,2),(631,2),(703,2),(715,2),(787,2),(798,2)):
        x=int(round(X(v))); d.rectangle([x,Y(top(v)),x+w-1,290],fill=BLUE[1]); d.line([x,Y(top(v)),x,290],fill=BLUE[2])
    for x in range(x0,x1+1): y=Y(top(345+(x-x0)/.28)); d.line([x,y-2,x,y+2],fill=BLUE[1]); d.point([x,y-2],fill=BLUE[2])
    # blue end panel with its white loggias, then the plain right wall
    xa,xb=int(X(856)),int(X(935)); d.rectangle([xa,Y(top(856)),xb,290],fill=BLUE[1]); d.rectangle([xa+4,Y(303),xb-1,290],fill=h('#e4e7ed'))
    for f in range(13): y=int(Y(312)+f*11.5); d.rectangle([xa+5,y,xb-3,y+7],fill=h('#7d88a0')); d.rectangle([xa+6,y+2,xb-4,y+6],fill=h(rn.choice(GL))); d.line([xa+11,y+2,xa+11,y+6],fill=h('#e4e7ed')); d.line([xa+4,y+9,xb-1,y+9],fill=h('#b8bfce'))
    d.polygon([(X(850),Y(226)),(X(990),Y(252)),(X(1016),290),(X(935),290),(X(935),Y(250))],fill=WALL[1]); 
    for x in range(int(X(938)),int(X(1012)),3): d.line([x,Y(262),x,290],fill=h('#a8a39f'))
    # masts and the big blue letters, stepping down with the roof
    for v,t_,c in((602,45,1),(648,105,0),(718,82,1),(778,120,0),(850,152,0)):
        d.line([X(v),Y(t_),X(v),Y(top(v))],fill=h('#dfe2e8')); 
        if c: d.rectangle([X(v)-1,Y(t_)+14,X(v)+1,Y(t_)+18],fill=h('#b8545a'))
    for v in(215,240,372,945): d.rectangle([X(v)-1,Y(top(max(v,345)))-9,X(v)+1,Y(top(max(v,345)))-4],fill=h('#e4e7ed'))
    x=int(X(413))
    for ch in 'SHAKARIM UNIVERSITY':
        if ch!=' ':
            y=int(round(Y(top(345+(x+2-x0)/.28))))-10
            for j,row in enumerate(GLYPH[ch].split()):
                for i,c in enumerate(row):
                    if c=='1': d.point([x+i,y+j],fill=h('#1c4fd6') if j<5 else h('#153fb0'))
        x+=6
    # low wing with the blue roof, entrance portico and dark dome
    d.polygon([(X(862),Y(755)),(X(1700),Y(690)),(X(1700),290),(X(862),290)],fill=WALL[1])
    for x in range(int(X(890)),W,11): d.rectangle([x,Y(795),x+7,Y(845)],fill=h('#e2e4e8')); d.rectangle([x+1,Y(799),x+3,Y(841)],fill=h('#66758f')); d.rectangle([x+5,Y(799),x+6,Y(841)],fill=h('#66758f'))
    d.polygon([(X(852),Y(748)),(X(1700),Y(682)),(X(1700),Y(712)),(X(862),Y(772))],fill=h('#2a5cb0')); d.line([(X(852),Y(748)),(X(1700),Y(682))],fill=h('#6f9be0')); d.rectangle([X(1000),Y(756),X(1014),290],fill=BLUE[1])
    q=h('#cdb995'); d.rectangle([X(786),Y(832),X(985),290],fill=h('#b9a584')); d.pieslice([X(832),Y(780),X(908),Y(862)],180,360,fill=h('#343d44')); d.line([X(845),Y(808),X(895),Y(808)],fill=h('#6d7a80')); d.arc([X(840),Y(786),X(900),Y(850)],200,260,fill=h('#8a979c'))
    d.rectangle([X(784),Y(828),X(942),Y(862)],fill=q); d.line([X(784),Y(828),X(942),Y(828)],fill=h('#e6d8ba')); d.rectangle([X(826),Y(841),X(904),Y(846)],fill=h('#3f63b8')); d.rectangle([X(838),Y(863),X(906),290],fill=h('#24262e'))
    for v in(820,912): d.rectangle([X(v),Y(862),X(v)+4,290],fill=h('#e0d0ae')); d.line([X(v)+4,Y(862),X(v)+4,290],fill=h('#a8946f'))
    # ground: plaza, lawn with yellow flower beds, brick path
    grad(b,[(0,'#9497a3'),(.4,'#8b8f9d'),(1,'#757a8b')],0,W,290,H); d=ImageDraw.Draw(b)
    d.rectangle([0,286,W,290],fill=h('#a9abb4')); d.line([0,290,W,290],fill=h('#7c8090'))
    y=294; k=0
    while y<H:
        st=3+k*.8; d.line([0,y,W,y],fill=h('#7f8393')); w=10+k*2.2
        for i in range(-34,35): v=270+i*w+(k%2)*w/2; d.line([v,y,v+(v-270)*.02,y+st],fill=h('#7f8393'))
        y+=st; k+=1
    noise(b,(0,292,W,H),[h('#a3a6b0'),h('#838797')],.02,rn,3,1)
    edge=[(0,340),(236,336),(212,360),(182,392),(158,H),(0,H)]; d.polygon(edge,fill=h('#58794f')); m=Image.new('L',b.size); ImageDraw.Draw(m).polygon(edge,fill=255); t,_=L(); td=ImageDraw.Draw(t); td.rectangle([0,0,W,H],fill=h('#58794f')); noise(t,(0,334,240,H),[h('#6b8c58'),h('#4a6a48'),h('#8a9660')],.24,rn,2,2); b.paste(t,(0,0),m); d=ImageDraw.Draw(b); d.line(edge[:5],fill=h('#b8bac2'),width=2)
    def bed(x,y,w,hh,red):
        d.ellipse([x-w,y-hh,x+w,y+hh],fill=h('#3f5f42'))
        for _ in range(int(w*hh*1.1)): a=rn.random()*math.tau; r=math.sqrt(rn.random()); u,v=x+math.cos(a)*r*w,y+math.sin(a)*r*hh-2; c=rn.choice(['#d06a4a','#b84f3f']) if red and abs(u-x)<w*.5 and v<y-1 else rn.choice(['#e8cc58','#f3e08a','#cfae42']); d.rectangle([u,v,u+1,v+1],fill=h(c))
    bed(180,349,24,4,0); bed(96,372,36,7,1); bed(214,342,12,2,1); bed(30,404,30,8,0)
    # monument with its low flower border
    d.rectangle([X(640),Y(948),X(878),Y(964)],fill=h('#6d7282')); 
    for v in range(int(X(646)),int(X(872)),2): d.point([v,Y(949)-rn.randint(0,2)],fill=h(rn.choice(['#c8606a','#e8a0a4','#f4e8ea'])))
    mx=X(764); d.rectangle([mx-6,Y(872),mx+5,Y(950)],fill=h('#5c6672')); d.rectangle([mx-6,Y(872),mx-4,Y(950)],fill=h('#7d8894')); d.rectangle([mx-7,Y(870),mx+6,Y(874)],fill=h('#7d8894'))
    G=[h('#7a7f88'),h('#9aa0a8'),h('#b8bdc4')]; d.polygon([(mx-6,Y(870)),(mx-7,Y(845)),(mx-3,Y(836)),(mx+3,Y(836)),(mx+6,Y(845)),(mx+5,Y(870))],fill=G[1]); d.line([mx-6,Y(846),mx-5,Y(868)],fill=G[2]); d.line([mx-4,Y(856),mx+4,Y(852)],fill=G[0]); d.line([mx+4,Y(846),mx+4,Y(868)],fill=G[0]); d.rectangle([mx-2,Y(818),mx+2,Y(836)],fill=G[1]); d.rectangle([mx-3,Y(814),mx+2,Y(820)],fill=G[2])
    # conifers and globe lamps
    def fir(x,y,hh,w):
        for i in range(hh):
            ww=w*(i/hh)**.8*(.78+.22*((i%9)/9)); d.line([x-ww,y-hh+i,x+ww,y-hh+i],fill=h('#2f4a42')); 
            for _ in range(int(ww/2)+1): u=x+rn.uniform(-ww,ww); d.point([u,y-hh+i],fill=h('#4a6a58' if u<x else '#22372f'))
    for x,y,hh,w in((166,298,56,14),(182,300,44,12),(196,301,38,10),(382,302,58,16),(406,306,74,22),(440,304,64,20),(476,308,80,24),(516,306,70,22)): fir(x,y,hh,w)
    def globe(x,y,hh): d.line([x,y,x,y-hh],fill=h('#d6dae2')); d.line([x+1,y,x+1,y-hh],fill=h('#8a90a0')); d.ellipse([x-3,y-hh-6,x+3,y-hh],fill=h('#f4f6fa')); d.arc([x-3,y-hh-6,x+3,y-hh],0,120,fill=h('#b8bfce'))
    globe(X(408),304,34); globe(X(548),297,20); globe(X(1080),300,26); globe(X(1128),304,36); globe(X(240),310,44)
    # bench on the right
    d.rectangle([366,300,386,301],fill=h('#9a6a48')); d.rectangle([366,295,386,297],fill=h('#a87850')); [d.line([v,295,v,306],fill=h('#3a3f4c')) for v in(368,384)]
    # leafy trees on the left: trunks here, crowns on their own layer so the wind can move them
    lv,_=L(); LG=('#2c4236','#41593f','#5d7748','#8a9a58')
    for x,y,s_ in((22,312,62),(74,308,56),(122,306,50)):
        pts=[]; trunk(d,x,y,s_,-math.pi/2+rn.uniform(-.1,.1),s_*.18,rn,pts,('#3a3632','#5c554c','#8a8276')); foliage(lv,pts,rn,LG,(17,25),1); d.rectangle([x-s_*.09,y-13,x+s_*.09,y],fill=h('#dfe2e4'))
    save(b,'university/back'); save(lv,'university/leaves')
    f,d=L(); pts=[(rn.uniform(-10,78)-0,rn.uniform(-8,150)) for _ in range(15)]; pts=[(x*(1-y/420),y) for x,y in pts]
    d.line([(-4,120),(30,60),(70,18)],fill=h('#4a443c'),width=4); d.line([(10,95),(60,84)],fill=h('#4a443c'),width=2); foliage(f,pts,rn,('#33492f','#4d6840','#74884a','#b3a95c'),(12,19),.9); save(f,'university/fg')
def rooms():
    rn=random.Random(8); b,d=L()
    # --- his room: gold-veined wallpaper, patterned carpet, desk
    grad(b,[(0,'#1c2754'),(.7,'#2f3f78')],0,270,0,302); d=ImageDraw.Draw(b)
    for _ in range(12):
        x,y=rn.randrange(0,262),rn.randrange(0,290)
        for k in range(rn.randint(6,20)): 
            x+=rn.choice((0,1,1)); y+=rn.choice((0,1,1,-1)); 
            if x<269: d.point([x,y],fill=h(rn.choice(['#5b6390','#4a5688','#8c8263'])))
    def window(x,y,w,hh,fr,moonx=None):
        d.rectangle([x-3,y-3,x+w+3,y+hh+3],fill=h(fr)); grad(b,NIGHT,x,x+w+1,y,y+hh+1); 
        for _ in range(26): d.point([x+rn.randrange(w),y+rn.randrange(int(hh*.7))],fill=h(rn.choice(['#c8d8ff','#8fa8e6'])))
        if moonx: d.ellipse([moonx-9,y+12,moonx+9,y+30],fill=h('#e9f0ff')); d.ellipse([moonx-4,y+16,moonx+1,y+21],fill=h('#bccdf0'))
        q=x
        while q<x+w: 
            ww=rn.randint(9,16); t=y+hh-rn.randint(12,34); d.rectangle([q,t,min(q+ww,x+w),y+hh],fill=h('#142355'))
            for wy in range(t+3,y+hh-2,5):
                for wx in range(q+2,min(q+ww,x+w)-2,4):
                    if rn.random()<.35: d.rectangle([wx,wy,wx+1,wy+1],fill=h('#ffd98a'))
            q+=ww
        d.line([x+w//2,y,x+w//2,y+hh],fill=h(fr),width=2); d.line([x,y+hh//3,x+w,y+hh//3],fill=h(fr),width=2); d.rectangle([x-6,y+hh+3,x+w+6,y+hh+6],fill=h(fr))
    window(150,128,64,84,'#7f93d0',197)
    d=ImageDraw.Draw(b)
    for s,x in((0,141),(1,213)):
        for k in range(10): d.line([x+k,120,x+k,226],fill=h(['#22336f','#2d438a','#3a559f'][k%3]))
    d.rectangle([136,117,228,119],fill=h('#8c8263'))
    d.rectangle([0,302,269,H],fill=h('#3b3352')); d.rectangle([0,296,269,302],fill=h('#1a2148'))
    for y in range(308,H,12): d.line([0,y,269,y],fill=h('#302a47'))
    # carpet
    d.rectangle([84,318,262,372],fill=h('#4a2540')); d.rectangle([88,322,258,368],outline=h('#c9b78a')); d.rectangle([93,327,253,363],outline=h('#7fa8ee'))
    for x in range(104,250,18): 
        for q in range(6): d.line([x-q,345-6+q,x+q,345-6+q],fill=h('#c9b78a' if q%2 else '#6f3a55')); d.line([x-q,345+6-q,x+q,345+6-q],fill=h('#c9b78a' if q%2 else '#6f3a55'))
    for x in range(84,262,3): d.point([x,373],fill=h('#c9b78a'))
    # bed (side on)
    d.rectangle([100,252,106,316],fill=h('#5a4256')); d.rectangle([104,284,236,312],fill=h('#2c3f86')); d.rectangle([104,280,236,288],fill=h('#8fa9e0'))
    for x in range(110,236,12): 
        for y in (292,302): d.rectangle([x,y,x+5,y+4],fill=h('#3d56a6' if (x//12+y//10)%2 else '#8a4a68'))
    d.rectangle([106,266,132,282],fill=h('#dfe8fb')); d.rectangle([106,276,132,282],fill=h('#a9bce6')); d.rectangle([104,312,108,320],fill=h('#5a4256')); d.rectangle([232,312,236,320],fill=h('#5a4256'))
    # shelf + desk lamp
    d.rectangle([40,170,112,173],fill=h('#6d5470')); x=44
    for c in rn.sample(['#5b8ae0','#e8f0ff','#c9b78a','#8a4a68','#3b7a76','#8dc0f7','#b5b4ee','#3560b8']*2,11): hh=rn.randint(14,22); d.rectangle([x,170-hh,x+4,169],fill=h(c)); d.point([x+1,170-hh+3],fill=h('#ffffff')); x+=5
    d.rectangle([20,254,82,258],fill=h('#6d5470')); d.rectangle([24,258,27,304],fill=h('#54405a')); d.rectangle([76,258,79,304],fill=h('#54405a')); d.rectangle([34,226,66,248],fill=h('#141b3c')); d.rectangle([36,228,64,246],fill=h('#4a7fd0')); d.rectangle([48,248,52,254],fill=h('#141b3c'))
    for k in range(5): d.line([39,231+k*3,39+rn.randint(8,20),231+k*3],fill=h('#cfe2ff'))
    glow(b,50,237,40,32,'#6fa0f0',50,5); d=ImageDraw.Draw(b)
    # picture of blue flowers over the bed
    d.rectangle([114,218,134,240],fill=h('#c9b78a')); d.rectangle([116,220,132,238],fill=h('#1b2f6c')); b.alpha_composite(hydrangea(6,'sky',4),(116,221))
    # --- her room: light wood wall, fairy lights, cushions
    grad(b,[(0,'#6f5c70'),(.75,'#a58a86')],270,W,0,302); d=ImageDraw.Draw(b)
    for x in range(270,W,22): d.line([x,0,x,302],fill=h('#7d6877'))
    for _ in range(150): x,y=rn.randrange(271,W),rn.randrange(0,296); d.line([x,y,x,y+rn.randint(3,12)],fill=h(rn.choice(['#8c7480','#b2968c','#947a82'])))
    window(330,132,64,82,'#e8eefc'); d=ImageDraw.Draw(b)
    for x in(321,391):
        for k in range(11): d.line([x+k,122,x+k,230],fill=h(['#dfe8fb','#c2d3f0','#f4f8ff'][k%3]))
    d.rectangle([316,119,408,121],fill=h('#e8eefc'))
    for i in range(270,W): 
        y=96+math.sin((i-270)*.055)*9; d.point([i,y],fill=h('#4a3b52'))
        if i%13==5: d.rectangle([i,y+1,i+1,y+3],fill=h('#ffe9b0')); 
    for i in range(275,W,13): glow(b,i,99+math.sin((i-270)*.055)*9,8,7,'#ffd98a',60,3)
    d=ImageDraw.Draw(b); d.rectangle([270,302,W,H],fill=h('#7a6270')); d.rectangle([270,296,W,302],fill=h('#e8eefc'))
    for y in range(308,H,12): d.line([270,y,W,y],fill=h('#6a5464'))
    d.ellipse([276,320,452,372],fill=h('#c2d3f0')); d.ellipse([282,324,446,368],fill=h('#dfe8fb')); d.ellipse([296,331,432,361],outline=h('#8fb6e6'))
    d.rectangle([436,246,442,316],fill=h('#e3d2c0')); d.rectangle([304,284,438,312],fill=h('#cdb9a8')); d.rectangle([304,280,438,288],fill=h('#f4f1ee')); d.rectangle([304,290,438,298],fill=h('#9fc0ee'))
    for x in range(306,438,8): d.point([x,294],fill=h('#ffffff')); d.point([x+4,292],fill=h('#ffffff'))
    d.ellipse([410,260,436,284],fill=h('#efe6dc')); d.ellipse([398,266,420,285],fill=h('#8fb6e6')); noise(b,(412,264,434,282),[h('#d9ccc0'),h('#ffffff')],.2,rn)
    d.rectangle([304,312,308,320],fill=h('#a58a78')); d.rectangle([434,312,438,320],fill=h('#a58a78'))
    d.rectangle([458,258,514,262],fill=h('#efe6dc')); d.rectangle([462,262,465,304],fill=h('#cdb9a8')); d.rectangle([507,262,510,304],fill=h('#cdb9a8')); d.polygon([(476,244),(492,244),(489,258),(479,258)],fill=h('#7fa8ee')); bush(b,484,246,15,8,rn,(5,7))
    for x,y in((424,150),(424,176),(448,160)): d.rectangle([x,y,x+17,y+20],fill=h('#ffffff')); d.rectangle([x+2,y+2,x+15,y+14],fill=h(rn.choice(['#f0a870','#5b8ae0','#8a8ad4']))); d.rectangle([x+2,y+10,x+15,y+14],fill=h('#2b3c78'))
    d.rectangle([269,0,271,H],fill=h('#0b1233')); save(b,'rooms/back')
def cafe():
    """mustard wall, framed prints, wall lamp, table lamp, green wall. Deliberately nothing else."""
    rn=random.Random(21); b,d=L(); grad(b,[(0,'#7c4c22'),(.35,'#b57628'),(1,'#d2912f')],0,W,0,262,16); d=ImageDraw.Draw(b)
    noise(b,(0,0,W,262),[h('#c08030'),h('#a96c27')],.02,rn,2,1); d.rectangle([0,34,W,40],fill=h('#e9dcc4')); d.rectangle([0,41,W,42],fill=h('#6b4326'))
    def frame(x,y,kind,w=38,hh=27):
        d.rectangle([x+1,y+2,x+w+2,y+hh+2],fill=h('#7c4c22')); d.rectangle([x,y,x+w,y+hh],fill=h('#efe6d6')); d.rectangle([x+3,y+3,x+w-3,y+hh-3],fill=h('#3a3440'))
        X,Y,X2,Y2=x+3,y+3,x+w-3,y+hh-3
        if kind=='dusk': grad(b,[(0,'#3a3f8c'),(.6,'#8a5a9c'),(1,'#f08a5a')],X,X2+1,Y,Y2+1); d.rectangle([X,Y2-5,X2,Y2],fill=h('#241c3a')); d.rectangle([X+20,Y2-9,X+30,Y2-5],fill=h('#1a1530')); d.rectangle([X+16,Y2-12,X+17,Y2-5],fill=h('#1a1530'))
        if kind=='bear': d.rectangle([X,Y,X2,Y2],fill=h('#cfc8bf')); c=h('#7d6a60'); d.ellipse([X+10,Y+3,X+22,Y+13],fill=c); d.ellipse([X+9,Y+1,X+13,Y+5],fill=c); d.ellipse([X+19,Y+1,X+23,Y+5],fill=c); d.ellipse([X+9,Y+10,X+23,Y+21],fill=c); d.ellipse([X+14,Y+7,X+18,Y+11],fill=h('#cdb9a8')); d.point([[X+13,Y+7],[X+19,Y+7]] and [X+13,Y+7,X+19,Y+7],fill=h('#1a1530'))
        if kind=='road': d.rectangle([X,Y,X2,Y2],fill=h('#6d5148')); d.rectangle([X,Y,X2,Y+8],fill=h('#3d2f38')); d.polygon([(X+15,Y+9),(X+17,Y+9),(X+26,Y2),(X+5,Y2)],fill=h('#a58a78'))
        if kind=='city': d.rectangle([X,Y,X2,Y2],fill=h('#b9b2ae')); [d.rectangle([X+q,Y2-rn.randint(6,16),X+q+4,Y2],fill=h(rn.choice(['#55505a','#746e76']))) for q in range(1,30,5)]; d.rectangle([X+10,Y2-7,X+18,Y2-2],fill=h('#c8433c'))
        if kind=='river': grad(b,[(0,'#6f8cc4'),(.5,'#f0b070'),(1,'#f0b070')],X,X2+1,Y,Y2+1); d.rectangle([X,Y+11,X2,Y+13],fill=h('#241c3a')); d.rectangle([X,Y+14,X2,Y2],fill=h('#8a90a8')); d.rectangle([X+12,Y+8,X+15,Y2],fill=h('#1a1a24')); d.rectangle([X+17,Y+9,X+20,Y2],fill=h('#14141d')); d.rectangle([X+12,Y+5,X+15,Y+7],fill=h('#d3935f')); d.rectangle([X+17,Y+6,X+20,Y+8],fill=h('#f3c7ae'))
        if kind=='flower': d.rectangle([X,Y,X2,Y2],fill=h('#26407f')); b.alpha_composite(hydrangea(8,'powder',3),(X+7,Y+1))
        d.line([x,y,x+w,y],fill=h('#ffffff'))
    for i,k in enumerate(('dusk','bear','city')): frame(168,104+i*34,k)
    for i,k in enumerate(('flower','river','road')): frame(316,104+i*34,k)
    # sconce
    d=ImageDraw.Draw(b); d.rectangle([249,128,251,140],fill=h('#c9b78a')); d.ellipse([245,136,255,146],fill=h('#a08a58')); d.polygon([(243,112),(257,112),(261,128),(239,128)],fill=h('#fff1cf')); glow(b,250,122,48,44,'#ffd98a',70,6)
    # wainscot + green lower wall
    d=ImageDraw.Draw(b); d.rectangle([0,216,W,244],fill=h('#2e1f1f')); 
    for x in range(0,W,10): d.rectangle([x+1,218,x+8,242],fill=h(rn.choice(['#4a3029','#3d2826','#55382d']))); d.line([x+2,218,x+2,242],fill=h('#694637'))
    d.rectangle([0,214,W,216],fill=h('#7a523c')); d.rectangle([0,244,W,246],fill=h('#6b2f2a')); d.rectangle([0,247,W,300],fill=h('#1f5a34')); noise(b,(0,247,W,300),[h('#246b3e'),h('#1a4c2f')],.05,rn,3,1)
    d.rectangle([0,298,W,302],fill=h('#122a24')); d.rectangle([0,303,W,H],fill=h('#2a2430'))
    for y in(303,318,338,364,396): d.line([0,y,W,y],fill=h('#1e1a26'))
    for i in range(-14,15): d.line([270+i*30,303,270+i*62,H],fill=h('#1e1a26'))
    # the lamp on the ledge
    d=ImageDraw.Draw(b)
    d.rectangle([269,220,271,238],fill=h('#c9b78a')); d.ellipse([262,236,278,243],fill=h('#c9a050')); d.polygon([(259,200),(281,200),(286,221),(254,221)],fill=h('#fff1cf')); [d.line([k,201,k+(k-270)*.2,220],fill=h('#f0cf94')) for k in range(261,282,5)]
    glow(b,270,210,86,70,'#ffcf78',95,8); 
    save(b,'cafe/back')
    # chairs + table (drawn around the couple)
    ch,d=L(60,72); G=[h(q) for q in('#12382c','#1d5542','#2f7a5c')]
    d.rounded_rectangle([4,6,17,44],5,fill=G[1]); d.rounded_rectangle([4,6,10,42],4,fill=G[2]); d.rounded_rectangle([6,36,46,47],4,fill=G[1]); d.rectangle([9,36,44,38],fill=G[2]); d.rectangle([8,44,44,47],fill=G[0])
    d.line([14,26,40,29],fill=h('#e0b860'),width=2); d.line([40,29,42,38],fill=h('#e0b860'),width=2); d.line([10,47,5,70],fill=h('#c9a050'),width=2); d.line([42,47,46,70],fill=h('#c9a050'),width=2); save(ch,'cafe/chair')
    t,d=L(90,56); d.rectangle([2,0,87,7],fill=h('#e0b060')); 
    for x in range(3,87,7):
        for y in(0,4): d.rectangle([x,y,x+5,y+2],fill=h(rn.choice(['#f0c878','#e8b860','#d8a04c','#f8dc9c'])))
    d.rectangle([0,8,89,15],fill=h('#b07a4a')); d.rectangle([0,8,89,9],fill=h('#d8a468')); d.line([0,12,89,12],fill=h('#8a5a38')); d.rectangle([42,16,48,50],fill=h('#3d2826')); d.rectangle([28,50,62,54],fill=h('#2e1f1f')); d.rectangle([43,16,44,50],fill=h('#694637')); save(t,'cafe/table')
    c,d=L(14,12); d.rectangle([1,2,9,9],fill=h('#f4f6ff')); d.rectangle([8,2,9,9],fill=h('#b8c4e4')); d.rectangle([1,4,9,5],fill=h('#6f9be0')); d.rectangle([10,3,12,7],outline=h('#e4eaff')); d.rectangle([2,2,8,2],fill=h('#6b4326')); d.rectangle([0,10,12,11],fill=h('#cfd9f2')); save(c,'cafe/cup')
def rink():
    rn=random.Random(31); T=480   # every scrolling layer tiles at 480
    s,_=L(); grad(s,[(0,'#0b1440'),(.3,'#1c3078'),(.55,'#4a6cc0'),(.68,'#9db8ec')]); stars(s,rn,110,190); moon(s,352,122,18); save(s,'rink/sky')
    def tile(im): 
        o=Image.new('RGBA',(T,H)); o.alpha_composite(im.crop((0,0,T,H))); o.alpha_composite(im.crop((T,0,W,H)),(0,0)); return o
    f,d=L()
    for x in range(-4,T,26):
        hh=rn.randint(38,74); q=x+rn.randint(0,8)
        for i in range(hh): w=(i/hh*13)*(.75+.25*((i%11)/11)); d.line([q-w,266-hh+i,q+w,266-hh+i],fill=h('#34549f' if (i%11)<7 else '#2a4488')); 
        for i in range(0,hh,11): w=(i/hh*11); d.line([q-w,266-hh+i,q,266-hh+i],fill=h('#a9c4f2'))
    save(tile(f),'rink/far')
    t,d=L()
    for x in(48,140,300,420):
        pts=[]; trunk(d,x,274,34,-math.pi/2+rn.uniform(-.1,.1),7,rn,pts,('#1e2450','#3a4378','#8fa3d8'))
        for a,b_ in pts:
            for _ in range(10): 
                u,v=a+rn.uniform(-9,9),b_+rn.uniform(-7,7); d.point([u,v],fill=h(rn.choice(['#e8f2ff','#bcd4ff'])))
            for _ in range(5): u,v=a+rn.uniform(-10,10),b_+rn.uniform(-8,8); d.rectangle([u,v,u+1,v+1],fill=h(rn.choice(['#ffe9b0','#8dc0f7','#ffffff'])))
        for y in range(240,274,4): d.point([x-3+(y//4)%6,y],fill=h('#ffe9b0'))
    # the big decorated tree from the photo
    x=222; y0=128
    for i in range(140):
        w=4+(i/140*42)*(.72+.28*((i%24)/24)); d.line([x-w,y0+i,x+w,y0+i],fill=h('#1c5257' if (i%24)<15 else '#143c48')); d.line([x-w,y0+i,x-w*.5,y0+i],fill=h('#2f7a70' if (i%24)<15 else '#1c5257'))
    for i in range(0,140,3):
        w=4+(i/140*42)*(.72+.28*((i%24)/24)); q=math.sin(i*.16)*w; d.rectangle([x+q,y0+i,x+q+1,y0+i+1],fill=h('#ffe9b0')); q=math.sin(i*.16+2)*w*.9; d.rectangle([x+q,y0+i,x+q+2,y0+i+1],fill=h(rn.choice(['#5b8ae0','#9cc2fb','#e8f0ff'])))
        q=rn.uniform(-w,w)*.9; d.rectangle([x+q,y0+i,x+q+1,y0+i+1],fill=h(rn.choice(['#ffd98a','#ffffff'])))
    for a in range(5): 
        an=-math.pi/2+a*math.tau/5; d.polygon([(x,y0-3),(x+math.cos(an-.35)*3,y0-3+math.sin(an-.35)*3),(x+math.cos(an)*9,y0-3+math.sin(an)*9),(x+math.cos(an+.35)*3,y0-3+math.sin(an+.35)*3)],fill=h('#fff3c9'))
    glow(t,x,y0-3,24,24,'#ffe9b0',90,6); glow(t,x,220,70,80,'#ffd98a',34,5)
    # string lights
    d=ImageDraw.Draw(t)
    for x0 in range(0,T,120):
        for i in range(120):
            y=176+math.sin(math.pi*i/120)*20; d.point([x0+i,y],fill=h('#24346c'))
            if i%10==5: d.rectangle([x0+i,y+1,x0+i+1,y+3],fill=h(['#ffe9b0','#bfe0ff'][(i//10)%2])); 
        d.rectangle([x0-1,172,x0+1,274],fill=h('#24346c'))
    save(tile(t),'rink/trees')
    g,d=L(); d.rectangle([0,262,W,270],fill=h('#e8f2ff')); noise(g,(0,258,W,264),[h('#e8f2ff')],.4,rn,5,2)
    d.rectangle([0,268,W,288],fill=h('#dfeaff')); d.rectangle([0,268,W,270],fill=h('#3f74cf')); d.rectangle([0,284,W,288],fill=h('#5b8ae0'))
    for x in range(0,T+61,60): d.line([x,270,x,284],fill=h('#a9bfea')); f=hydrangea(6,rn.choice(['sky','powder','deep']),x); g.alpha_composite(f,(min(W-16,x+22),269))
    d=ImageDraw.Draw(g); grad(g,[(0,'#8fb6ee'),(.25,'#b9d6fa'),(1,'#5f8cd4')],0,W,289,H,16); d=ImageDraw.Draw(g)
    for x0 in range(0,T,20):
        c=rn.choice(['#ffe9b0','#e8f2ff','#cfe6ff'])
        for y in range(292,350,3): 
            if rn.random()<.7: q=rn.randint(1,4); d.line([x0-q,y,x0+q,y],fill=h(c if y<320 else '#c9e0fb'))
    for _ in range(46): x,y,w=rn.randrange(T-60),rn.randrange(298,H),rn.randint(14,58); d.arc([x,y,x+w,y+w*.22],rn.choice((180,0)),rn.choice((300,360)),fill=h('#e8f4ff'))
    save(g.crop((0,0,T,H)),'rink/ice')
def umbrella():
    rn=random.Random(41); T=480
    def tile(im): o=Image.new('RGBA',(T,H)); o.alpha_composite(im.crop((0,0,T,H))); o.alpha_composite(im.crop((T,0,W,H)),(0,0)); return o
    s,_=L(); grad(s,[(0,'#0a1236'),(.4,'#1a2c68'),(.7,'#38559c')]); save(clouds(rn,16,40,200,('#1b2c60','#2a4080','#46629f')),'walk/clouds'); save(s,'walk/sky')
    f,d=L()
    for x,w,y in((0,96,170),(100,70,205),(176,110,156),(290,84,196),(380,98,176)): panel(f,x,y,w,288,rn,FAR,14,16,.34)
    save(tile(f),'walk/far')
    g,d=L(); ground(g,rn,300,1,1); lv,_=L()
    for x in(60,215,372):
        pts=[]; trunk(d,x,284,42,-math.pi/2+rn.uniform(-.08,.08),9,rn,pts,BARK); foliage(lv,pts,rn,LEAFN,(12,18)); d.rectangle([x-5,270,x+5,284],fill=h('#8fa3d8'))
    for x in(20,140,300,440): bush(g,x,294,16,6,rn,(5,7))
    for x in(130,370):
        lx,ly=lamp(g,x,292,106,1); cone(g,lx,ly,4,lx,310,44,'#ffe2a0',24); d=ImageDraw.Draw(g)
        a=Image.new('RGBA',g.size); dd=ImageDraw.Draw(a)
        for k,al in((60,34),(42,34),(24,40)): dd.ellipse([lx-k,308-k*.24,lx+k,308+k*.24],fill=(*h('#ffe0a0'),al))
        for j in range(334,414,2): w=4+((j*7)%8); dd.line([lx-w,j,lx+w,j],fill=(*h('#ffd98a'),100-int((j-334)*1)))
        g.alpha_composite(a)
    save(g.crop((0,0,T,H)),'walk/ground'); save(tile(lv),'walk/leaves')
    # rear view: one-point perspective street
    b,d=L(); grad(b,[(0,'#0a1236'),(.35,'#1a2c68'),(.6,'#4668b4')],n=16); b.alpha_composite(clouds(rn,12,30,170,('#1b2c60','#2a4080','#46629f'))); vx,vy=270,236
    glow(b,vx,vy-4,120,70,'#9fc0ff',70,7); d=ImageDraw.Draw(b)
    def P(X,Y,Z): k=1/Z; return (vx+X*k,vy+Y*k)
    for z in (6,5,4.2,3.4,2.7,2.1,1.6,1.2):   # facades both sides, far->near
        for sd in(-1,1):
            z2=z*1.22; X=sd*230; top=-210-((int(z*10)*37)%60); q=[P(X,top,z),P(X,top,z2),P(X,64,z2),P(X,64,z)]; fg=1/z
            c=[int(a+(b_-a)*min(1,fg*1.3)) for a,b_ in zip(h('#36529c'),h('#2a3a78'))]; d.polygon(q,fill=tuple(c)); x0=P(X,0,z)[0]; x1=P(X,0,z2)[0]
            fx=[P(X,top,z),P(X+sd*200,top,z),P(X+sd*200,64,z),P(X,64,z)]; d.polygon(fx,fill=tuple(int(v*.78) for v in c)); 
            n=max(2,int(abs(x1-x0)/6))
            for r in range(9):
                Y0=top+14+r*28
                if Y0>30: break
                for k in range(n):
                    za=z+(z2-z)*(k+.25)/n; zb=z+(z2-z)*(k+.75)/n; a1,a2=P(X,Y0,za),P(X,Y0,zb); b1,b2=P(X,Y0+15,za),P(X,Y0+15,zb)
                    d.polygon([a1,a2,b2,b1],fill=h(rn.choice(['#ffd98a','#ffc76a','#ffe6ab']) if rn.random()<.34 else '#16245a'))
    # ground planes
    d.rectangle([0,vy+int(64/6),W,H],fill=h('#1d2857'))
    d.polygon([P(-230,64,6),P(-60,64,6),P(-60*1,64,.33),P(-230,64,.33)],fill=h('#173049')); d.polygon([P(60,64,6),P(230,64,6),P(230,64,.33),P(60,64,.33)],fill=h('#173049'))
    d.polygon([P(-52,64,6),P(52,64,6),P(52,64,.33),P(-52,64,.33)],fill=h('#41528d'))
    z=6
    while z>.33: a,c=P(-52,64,z),P(52,64,z); d.line([a,c],fill=h('#32417a')); z*=.86
    for X in(-52,-26,0,26,52): d.line([P(X,64,6),P(X,64,.33)],fill=h('#7285c0' if abs(X)==52 else '#35457f'))
    for _ in range(40):
        z=1/rn.uniform(.25,2.6); X=rn.uniform(-46,46); x,y=P(X,64,z); w=9/z; d.ellipse([x-w,y-w*.13,x+w,y+w*.13],fill=h('#2f458e')); d.line([x-w*.5,y-1,x+w*.2,y-1],fill=h('#5f86d0'))
    lvs=Image.new('RGBA',b.size)
    for z in(5,3.7,2.8,2.1,1.55,1.15,.86):
        k=1/z
        for sd in(-1,1):
            x,y=P(sd*78,64,z); pts=[]; trunk(d,x,y,44*k*.95,-math.pi/2-sd*.03,8.5*k,rn,pts,BARK); foliage(b if z>1.2 else lvs,pts,rn,LEAFN if z<3 else ('#17305e','#20466f','#2f6580','#3f7f8c'),(10*k+3,17*k+3),.9,-sd); d=ImageDraw.Draw(b)
            bx,by=P(sd*64,64,z*.93)
            if k>.3: bush(b,bx,by+2,11*k+3,int(5+k*3),rn,(max(3,int(4*k)),max(4,int(7*k)))); d=ImageDraw.Draw(b)
        z3=z*.9; k=1/z3
        for sd in(-1,1):
            x,y=P(sd*57,64,z3); hh=108*k; d.line([x,y,x,y-hh],fill=h('#1a2344'),width=max(1,int(2.2*k))); lx=x-sd*12*k; d.line([x,y-hh,lx,y-hh-3*k],fill=h('#1a2344'),width=max(1,int(2*k))); d.rectangle([lx-3*k,y-hh-3*k,lx+3*k,y-hh-1.5*k],fill=h('#fff6d8')); glow(b,lx,y-hh-2*k,20*k,16*k,'#ffe2a0',70,5)
            a=Image.new('RGBA',b.size); dd=ImageDraw.Draw(a); w=26*k; dd.ellipse([lx-w,y-w*.2,lx+w,y+w*.2],fill=(*h('#ffe0a0'),46)); 
            for j in range(int(y+4*k),int(min(H,y+46*k)),2): ww=(2+((j*5)%4))*k; dd.line([lx-ww,j,lx+ww,j],fill=(*h('#ffd98a'),70))
            b.alpha_composite(a); d=ImageDraw.Draw(b)
    save(b,'walk/rear'); save(lvs,'walk/rearleaves')
    # umbrella: blue version of the real one with its swirls
    for nm,back in(('umbrella',0),('umbrella_back',1)):
        u,d=L(104,40); C4=[h(q) for q in('#1f3f8c','#3563bd','#5f92e6','#a9d0ff')]
        for x in range(2,102):
            t=(x-52)/50; y=36-34*math.sqrt(max(0,1-t*t)); 
            seg=abs(((t*2.2)%1)-.5); yb=36-3*math.sin(math.pi*((t*2.5+2.5)%1))
            for yy in range(int(y),int(yb)+1): 
                k=1+(t<-.15)+(yy<y+4 and t<.5); d.point([x,yy],fill=C4[min(3,k) if not back else max(0,k-1+(yy<y+3))])
        for k in(-.6,-.2,.2,.6):
            for i in range(35): yy=2+i; d.point([52+k*50*math.sqrt(max(0,1-((36-yy)/34)**2)),yy],fill=C4[0])
        for cx,cy,r in((22,24,6),(42,14,5),(66,16,6),(85,26,5),(54,27,4)):
            for a in range(26): q=a/26*5.2; rr=r*(1-a/30); d.point([cx+math.cos(q)*rr,cy+math.sin(q)*rr*.8],fill=C4[3])
        d.rectangle([51,0,53,3],fill=h('#dfe9fb')); save(u,'walk/'+nm)
if __name__=='__main__':
    street(); university(); rooms(); cafe(); rink(); umbrella()
