"""Eight worlds for the playful NO route"""
from bg_story import *
def city():
    rn=random.Random(51); s,_=L(); grad(s,[(0,'#0b1030'),(.45,'#232c66'),(.72,'#4d5a9e')]); s.alpha_composite(clouds(rn,20,10,170,('#1a2150','#2b3670','#46549a'))); d=ImageDraw.Draw(s)
    for x in range(-10,W,34):
        w,t=rn.randint(26,44),rn.randint(96,196); c=rn.choice(['#2a3672','#313e80','#26306a']); d.rectangle([x,t,x+w,292],fill=h(c)); d.rectangle([x,t,x+1,292],fill=h('#46559c'))
        for y in range(t+6,286,7):
            for q in range(x+4,x+w-3,6):
                if rn.random()<.32: d.rectangle([q,y,q+2,y+3],fill=h(rn.choice(['#ffd98a','#a9c8ff','#ffe6ab'])))
        if rn.random()<.5: d.line([x+w//2,t-16,x+w//2,t],fill=h('#46559c')); d.point([x+w//2,t-17],fill=h('#ff8a7a'))
    save(s,'no/city_back')
    g,d=L(); ground(g,rn,300)
    for x,w,c,aw in((-6,150,'#3a4788',('#3560b8','#e8f0ff')),(370,176,'#454f8e',('#5b8ae0','#fff3c9'))):
        d.rectangle([x,150,x+w,290],fill=h(c)); d.rectangle([x,146,x+w,152],fill=h('#7285c0')); noise(g,(max(0,x),153,min(W,x+w),290),[h('#4a589c'),h('#303c78')],.03,rn,4,1)
        for q in range(x+12,x+w-18,30): d.rectangle([q,166,q+17,188],fill=h('#7285c0')); d.rectangle([q+1,167,q+16,187],fill=h(rn.choice(['#ffd98a','#1b2c66','#ffe6ab']))); d.line([q+8,167,q+8,187],fill=h('#7285c0'))
        d.rectangle([x+8,224,x+w-8,284],fill=h('#ffdf9a')); d.rectangle([x+8,262,x+w-8,284],fill=h('#e0ae62'))
        for q in range(x+14,x+w-14,13): f=hydrangea(rn.randint(5,8),rn.choice(['sky','white','deep','powder']),q); g.alpha_composite(f,(max(0,min(W-20,q)),252+rn.randint(-4,4)))
        d=ImageDraw.Draw(g)
        for q in range(x+4,x+w-4,8): k=((q-x)//8)%2; d.polygon([(q,206),(q+8,206),(q+9,222),(q-1,222)],fill=h(aw[k])); d.pieslice([q-1,217,q+9,227],0,180,fill=h(aw[k]))
        for q in (x+48,x+w-48): d.line([q,228,q,284],fill=h('#7a5a4a'),width=2)
        glow(g,x+w/2,262,w*.62,46,'#ffd98a',60,6); d=ImageDraw.Draw(g)
        for j in range(334,410,3): d.line([x+20+(j*7)%15,j,x+w-20-(j*5)%19,j],fill=h('#4a4a78' if j%2 else '#3a3f78'))
    for q in(188,356): lamp(g,q,292,110,1 if q<270 else -1)
    save(g,'no/city_ground')
def castle():
    rn=random.Random(52); b,_=L(); grad(b,[(0,'#1c2f7a'),(.4,'#5a7fd0'),(.68,'#cfe0fb')]); b.alpha_composite(clouds(rn,16,30,200,('#8aa8e6','#b9d0f7','#eef5ff'))); d=ImageDraw.Draw(b)
    for a,c in((0,'#7f9fdc'),(1,'#5f80c4')):
        for x in range(-40,W,70): q=rn.randint(40,90); d.polygon([(x-60,290),(x+rn.randint(-9,9),290-q+a*20),(x+70,290)],fill=h(c))
    st=R('#5668a4','#8295cc','#b6c5ee')
    def tower(x,w,t,base=296,roof=36):
        d.rectangle([x,t,x+w,base],fill=st[1]); d.rectangle([x,t,x+w*.22,base],fill=st[2]); d.rectangle([x+w*.76,t,x+w,base],fill=st[0])
        for y in range(t+6,base,8):
            for q in range(int(x+(y//8%2)*5),int(x+w),11): 
                if rn.random()<.5: d.line([q,y,min(q+6,x+w),y],fill=st[0])
        for q in range(int(x-3),int(x+w+3),7): d.rectangle([q,t-6,q+3,t],fill=st[2])
        d.rectangle([x-3,t-1,x+w+3,t+3],fill=st[2])
        if roof: 
            for i in range(roof): ww=(w/2+5)*i/roof; d.line([x+w/2-ww,t-6-roof+i,x+w/2+ww,t-6-roof+i],fill=h('#2c4f9f')); d.line([x+w/2-ww,t-6-roof+i,x+w/2-ww*.4,t-6-roof+i],fill=h('#5b8ae0'))
            d.line([x+w/2,t-6-roof-13,x+w/2,t-6-roof],fill=h('#2a3672')); d.polygon([(x+w/2+1,t-19-roof),(x+w/2+12,t-15-roof),(x+w/2+1,t-11-roof)],fill=h('#e8f0ff'))
        for y in range(t+16,base-24,34): d.rectangle([x+w/2-3,y,x+w/2+3,y+11],fill=h('#1b2550')); d.pieslice([x+w/2-3,y-4,x+w/2+3,y+3],180,360,fill=h('#1b2550')); d.rectangle([x+w/2-2,y+3,x+w/2+2,y+10],fill=h('#ffd98a'))
    tower(210,30,120); tower(306,30,120); tower(252,42,84,296,46); 
    d.rectangle([150,206,396,296],fill=st[1]); noise(b,(150,212,396,296),[st[0],st[2]],.025,rn,6,1); [d.rectangle([q,199,q+7,206],fill=st[2]) for q in range(150,396,13)]
    tower(132,34,160); tower(380,34,160)
    d.rectangle([248,236,298,298],fill=h('#33407c')); d.pieslice([248,212,298,262],180,360,fill=h('#33407c')); d.rectangle([253,238,293,298],fill=h('#5a4256')); d.pieslice([253,217,293,259],180,360,fill=h('#5a4256')); [d.line([q,222,q,298],fill=h('#3d2b40')) for q in range(258,293,7)]
    for q in(188,340): d.rectangle([q,214,q+18,262],fill=h('#3560b8')); d.polygon([(q,262),(q+18,262),(q+9,270)],fill=h('#3560b8')); b.alpha_composite(hydrangea(7,'white',q),(q,226)); d=ImageDraw.Draw(b)
    save(b,'no/castle_back')
    g,d=L(); d.rectangle([0,288,W,H],fill=h('#3f7f7a')); noise(g,(0,288,W,H),[h('#4f9688'),h('#2f6a6c'),h('#6fb09a')],.16,rn,2,2); 
    d.polygon([(250,290),(296,290),(400,H),(140,H)],fill=h('#9fb0dc')); 
    for y in(294,302,314,330,350,376,404):
        k=(y-290)/130; [d.line([273+u*(23+k*107),y,273+u*(23+k*107)*1.03,y+4+k*18],fill=h('#7f92c8')) for u in(-.8,-.45,-.1,.25,.6)]; d.line([273-(23+k*107),y,273+23+k*107,y],fill=h('#7f92c8'))
    for x in(60,150,400,490): bush(g,x,306,30,14,rn,(6,10))
    bush(g,70,420,70,20,rn,(9,14)); bush(g,480,420,70,20,rn,(9,14)); save(g,'no/castle_ground')
def space():
    rn=random.Random(53); s,_=L(); grad(s,[(0,'#050820'),(.5,'#101a52'),(1,'#1f1a52')]); 
    for _ in range(34): x=rn.randrange(W); y=int(330-x*.42+rn.gauss(0,40)); glow(s,x,y,rn.randint(30,70),rn.randint(16,34),rn.choice(['#3560b8','#5a5aa8','#5b8ae0','#8a8ad4']),16,3)
    stars(s,rn,520,419); d=ImageDraw.Draw(s)
    for _ in range(16): x,y=rn.randrange(W),rn.randrange(H); d.line([x-3,y,x+3,y],fill=h('#c8d8ff')); d.line([x,y-3,x,y+3],fill=h('#c8d8ff')); d.point([x,y],fill=h('#ffffff'))
    save(s,'no/space_sky')
    def planet(r,cols,ring=0,craters=0):
        im,d=L(r*4,r*2+8); c=(r*2,r+4)
        def disc():
            for y in range(-r,r+1):
                w=int(math.sqrt(r*r-y*y)); b=cols[int((y+r)*1.0/(2*r+1)*7+math.sin(y*.5)*.6)%len(cols)]
                d.line([c[0]-w,c[1]+y,c[0]+w,c[1]+y],fill=h(b))
                sh=int(w*1.0); 
                for x in range(-w,w+1):
                    if x*.6+y*.8>r*.42: q=im.getpixel((c[0]+x,c[1]+y)); d.point([c[0]+x,c[1]+y],fill=tuple(int(v*.55) for v in q[:3]))
                    elif x*.6+y*.8<-r*.66: q=im.getpixel((c[0]+x,c[1]+y)); d.point([c[0]+x,c[1]+y],fill=tuple(min(255,int(v*1.2)) for v in q[:3]))
        if ring: d.ellipse([c[0]-r*1.8,c[1]-r*.42,c[0]+r*1.8,c[1]+r*.42],outline=h('#b9d8f8'),width=max(2,r//8))
        disc()
        for _ in range(craters): a,q=rn.random()*6.28,rn.random()*r*.7; x,y=c[0]+math.cos(a)*q,c[1]+math.sin(a)*q; k=rn.randint(2,5); d.ellipse([x-k,y-k*.8,x+k,y+k*.8],fill=h('#8a93b8'))
        if ring: 
            t=im.copy(); ImageDraw.Draw(t).ellipse([c[0]-r*1.8,c[1]-r*.42,c[0]+r*1.8,c[1]+r*.42],outline=h('#dcebff'),width=max(2,r//8)); t2=t.crop((0,c[1],im.width,im.height)); im.paste(t2,(0,c[1]))
        return im
    save(planet(34,['#3560b8','#5b8ae0','#8dc0f7','#5b8ae0','#d3ebff'],1),'no/planet1'); save(planet(18,['#8a8ad4','#b5b4ee','#5a5aa8']),'no/planet2'); save(planet(26,['#c2cbe6','#d9e0f4','#b3bddd'],0,9),'no/planet3')
    e,d=L(W,110); 
    for y in range(110):   # curve of earth
        w=math.sqrt(max(0,620**2-(620-y)**2)); d.line([270-w,y,270+w,y],fill=h('#3b6fd0' if y>3 else '#cfe6ff' if y<2 else '#8dc0f7'))
    for _ in range(60):
        x,y=rn.randrange(W),rn.randrange(18,108); w=rn.randint(8,40); 
        if abs(x-270)+w<math.sqrt(max(0,620**2-(620-y+4)**2)): d.ellipse([x-w,y-w*.12,x+w,y+w*.12],fill=h(rn.choice(['#4f9688','#6fb09a','#e8f2ff','#ffffff','#5b8ae0'])))
    save(e,'no/earth')
def beach():
    """sunset palette from the riverside photo"""
    rn=random.Random(54); b,_=L(); grad(b,[(0,'#4a68b0'),(.16,'#8fa3cc'),(.32,'#e6cfa8'),(.44,'#ffc978'),(.52,'#ff9d5c')],0,W,0,420,20); c=clouds(rn,10,60,180,('#d9a08a','#f2bf98','#ffe0b8')); b.alpha_composite(c); d=ImageDraw.Draw(b)
    glow(b,270,214,120,66,'#fff0c0',90,8); d.ellipse([248,192,292,236],fill=h('#fff6d8')); 
    for x in range(0,W): 
        q=8+5*math.sin(x*.05)+4*math.sin(x*.13)+rn.random()*4-(14 if 190<x<350 else 0)*math.sin((x-190)/160*math.pi)*.9; d.line([x,224-q,x,226],fill=h('#241c3a'))
    for x,q in((60,16),(76,24),(430,20),(462,13)): d.rectangle([x,222-q-6,x+12,224],fill=h('#2f2548'))
    grad(b,[(0,'#f0a878'),(.3,'#b59ab0'),(1,'#4f679f')],0,W,226,300,14); save(b,'no/beach_back')
    w_,d=L()
    for y in range(228,300,3):
        for _ in range(16): x=rn.randrange(W); q=rn.randint(3,16)*(1+(y-228)/50); d.line([x-q,y,x+q,y],fill=h(rn.choice(['#ffd9a0','#7f8fc0','#dfe6fb','#5f78b4'])))
        q=22+((y*5)%17); d.line([270-q,y,270+q,y],fill=h('#fff0c0'))
    save(w_,'no/beach_water')
    g,d=L(); 
    for x in range(W): t=293+2*math.sin(x*.04); d.line([x,t,x,H],fill=h('#b88f7c'))
    grad(g,[(0,'#c79f86'),(1,'#7a6480')],0,W,297,H); d=ImageDraw.Draw(g); noise(g,(0,300,W,H),[h('#d9b498'),h('#a07f80'),h('#e8c9a8')],.05,rn,3,1)
    for x,y in((96,326),(380,318),(430,350),(160,372),(320,392)): d.ellipse([x-5,y-3,x+5,y+3],fill=h('#e8f0ff')); d.arc([x-5,y-3,x+5,y+3],0,180,fill=h('#8fa6d6')); d.point([x,y-1],fill=h('#8fb6e6'))
    bush(g,44,330,34,14,rn,(6,10)); bush(g,496,332,34,14,rn,(6,10)); save(g,'no/beach_ground')
def winter():
    rn=random.Random(55); s,_=L(); grad(s,[(0,'#0e1a52'),(.3,'#2c4a9f'),(.62,'#8fb6ee'),(.7,'#dcebff')]); stars(s,rn,110,170); d=ImageDraw.Draw(s)
    for k in range(3):   # aurora
        for x in range(0,W,2):
            y=70+k*22+math.sin(x*.018+k*1.7)*20; a=Image.new('RGBA',(2,34)); 
            for j in range(34): a.putpixel((0,j),(*h(['#8ff0d8','#8dc0f7','#b5b4ee'][k]),int(70*(j/34)))) ; a.putpixel((1,j),(*h(['#8ff0d8','#8dc0f7','#b5b4ee'][k]),int(70*(j/34))))
            s.alpha_composite(a,(x,int(y)))
    for a,c,cc in((0,'#7f9fdc','#e8f2ff'),(1,'#5a7fca','#dcebff')):
        for x in range(-20,W+40,92-a*20): q=rn.randint(70,118)-a*30; p=(x+rn.randint(-9,9),286-q); d.polygon([(x-74,288),p,(x+80,288)],fill=h(c)); d.polygon([(p[0]-20,p[1]+28),p,(p[0]+22,p[1]+29),(p[0]+10,p[1]+23),(p[0]+2,p[1]+34),(p[0]-9,p[1]+22)],fill=h(cc))
    save(s,'no/winter_back')
    g,d=L()
    for x in range(W): t=284+4*math.sin(x*.021+1); d.line([x,t,x,H],fill=h('#e8f2ff'))
    grad_y=[(0,'#e8f2ff'),(1,'#a9c4f2')]; t,_=L(); grad(t,grad_y,0,W,290,H); g.alpha_composite(t); d=ImageDraw.Draw(g); noise(g,(0,292,W,H),[h('#ffffff'),h('#c2d8f8')],.03,rn,5,1)
    for x,hh in((30,120),(92,92),(150,66),(392,72),(446,104),(512,126)):
        for i in range(hh): w=(i/hh*hh*.34)*(.72+.28*((i%22)/22)); d.line([x-w,292-hh+i,x+w,292-hh+i],fill=h('#1c4a66' if (i%22)<14 else '#143650')); d.line([x-w,292-hh+i,x+w*(.4 if (i%22)<6 else -.5),292-hh+i],fill=h('#f4f8ff' if (i%22)<6 else '#2f6a86'))
        d.rectangle([x-2,292,x+2,298],fill=h('#3a3450')); d.ellipse([x-hh*.36,294,x+hh*.36,302],fill=h('#dcebff'))
    d.polygon([(404,268),(430,250),(456,268)],fill=h('#ffffff')); d.rectangle([408,268,452,294],fill=h('#5a4256')); [d.line([408,y,452,y],fill=h('#43304a')) for y in range(272,294,5)]; d.rectangle([416,274,426,284],fill=h('#ffd98a')); d.rectangle([434,274,444,294],fill=h('#33243c')); glow(g,421,279,26,22,'#ffd98a',70,5); save(g,'no/winter_ground')
def battle():
    rn=random.Random(56); s,_=L(); grad(s,[(0,'#0b0f30'),(.4,'#2a2560'),(.68,'#5a5aa8')]); s.alpha_composite(clouds(rn,24,20,200,('#1a1a4a','#33306e','#54509a'))); d=ImageDraw.Draw(s)
    for a,c in((0,'#33306e'),(1,'#25245a')):
        for x in range(-30,W+30,48): q=rn.randint(34,100)-a*20; d.polygon([(x-34,290),(x-6,290-q),(x+5,290-q+rn.randint(2,12)),(x+38,290)],fill=h(c)); d.line([x-6,290-q,x-26,276],fill=h('#54509a'))
    save(s,'no/battle_back')
    g,d=L(); grad(g,[(0,'#4a4c8c'),(1,'#1c1c48')],0,W,286,H); d=ImageDraw.Draw(g); d.rectangle([0,286,W,288],fill=h('#7f82c4'))
    for y in(296,310,330,358,392): d.line([0,y,W,y],fill=h('#33336c'))
    for i in range(-12,13): d.line([270+i*32,288,270+i*78,H],fill=h('#33336c'))
    noise(g,(0,290,W,H),[h('#5a5c9c'),h('#2a2a5c')],.03,rn,4,1); save(g,'no/battle_ground')
    fr=[]
    for k in range(4):   # Loneliness: a big, soft, sad shadow creature
        m,d=L(120,116); sq=[0,2,4,2][k]; cols=['#1b1b48','#2f3078','#4a4c9c','#7476c4']
        for q,(c,o) in enumerate(zip(cols,(0,3,9,17))):
            pts=[]
            for a in range(0,361,8):
                r=math.radians(a); rr=(48-o)*(1+.05*math.sin(a*.12+k*1.5)); pts.append((60-o*.35+math.cos(r)*(rr+sq*.6),62-o*.4+math.sin(r)*(rr-sq)))
            d.polygon(pts,fill=h(c)) if q<2 else d.chord([60-o*.4-(48-o),58-o*.6-(48-o)+sq,60-o*.4+(34-o),58-o*.6+(24-o)],160,320,fill=h(c))
        for x in range(10,112,10): d.ellipse([x-4,100-sq+(x+k*7)%6,x+7,113],fill=h('#1b1b48'))
        for x,s_ in((26,-1),(92,1)): d.polygon([(x,26+sq),(x+s_*13,3+sq),(x+s_*-9,18+sq)],fill=h('#2f3078'))
        for ex in(36,64): d.ellipse([ex,46+sq,ex+16,64+sq],fill=h('#e8f0ff')); d.ellipse([ex+1,53+sq,ex+9,63+sq],fill=h('#1b1b48')); d.point([ex+3,55+sq],fill=h('#ffffff')); d.line([ex-1,(44 if ex>50 else 49)-(-1)*0+sq,ex+16,(49 if ex>50 else 44)+sq],fill=h('#1b1b48'),width=2)
        d.arc([44,72+sq,70,86+sq],190,350,fill=h('#e8f0ff'),width=2); d.rectangle([40,66+sq+(k*3),42,69+sq+(k*3)],fill=h('#8dc0f7'))
        d.line([22,60+sq,30,66+sq,24,74+sq,32,80+sq],fill=h('#7476c4')); fr.append(m)
    o=Image.new('RGBA',(480,116)); [o.paste(f,(i*120,0)) for i,f in enumerate(fr)]; save(o,'no/monster')
def garden():
    rn=random.Random(57); s,_=L(); grad(s,[(0,'#101f5c'),(.35,'#3f66bc'),(.62,'#a9c8f5'),(.7,'#e3dcf7')]); s.alpha_composite(clouds(rn,14,40,190,('#6f92d8','#a9c4f2','#e8f2ff'))); stars(s,rn,70,110); d=ImageDraw.Draw(s)
    for a,c in((0,'#5f86c8'),(1,'#47709f'),(2,'#2f5f80')):
        for x in range(W): q=34-a*9+12*math.sin(x*.018+a*2)+5*math.sin(x*.05+a); d.line([x,280-q,x,300],fill=h(c))
    save(s,'no/garden_back')
    g,d=L(); d.rectangle([0,276,W,H],fill=h('#2f6a6c')); noise(g,(0,276,W,H),[h('#3f7f7a'),h('#255a60')],.2,rn,2,2)
    d.polygon([(262,278),(278,278),(350,H),(190,H)],fill=h('#cdb9b4')); noise(g,(240,300,300,H),[h('#dfcfc8'),h('#b39c9c')],.05,rn,4,1)
    # arch
    for r in(62,58): d.arc([270-r,170,270+r,300],180,360,fill=h('#e8eefc'),width=2)
    for x in(208,331): d.rectangle([x,234,x+1,292],fill=h('#e8eefc'))
    for a in range(-10,191,9): r=math.radians(a); x,y=270-math.cos(r)*60,236-math.sin(r)*66 if a>=0 else 250; f=hydrangea(rn.randint(7,10),rn.choice(['sky','white','powder','deep','white']),a+20); g.alpha_composite(leaf(12,0,rn.random()<.5),(int(x-6),int(y))); g.alpha_composite(f,(int(x-9),int(y-9)))
    for y,n in((294,9),(312,8),(338,7)):
        for i in range(n):
            x=int((i+.5)*W/n+rn.randint(-8,8)); 
            if abs(x-270)>30+(y-290)*.75: bush(g,x,y,26+(y-294)*.35,12,rn,(6+(y-294)//14,10+(y-294)//10))
    save(g,'no/garden_ground')
    f,_=L(); 
    for x in(20,80,460,525): bush(f,x,428,58,18,rn,(13,20))
    bush(f,150,440,44,12,rn,(11,16)); bush(f,390,440,44,12,rn,(11,16)); save(f,'no/garden_fg')
def arcade():
    rn=random.Random(58); b,d=L(); grad(b,[(0,'#0a0d2c'),(.7,'#1f2560')],0,W,0,290); d=ImageDraw.Draw(b)
    for x in range(0,W,36): d.line([x,0,x,288],fill=h('#182052'))
    for y in(70,74): d.line([0,y,W,y],fill=h('#5b8ae0'))
    glow(b,270,72,330,18,'#5b8ae0',50,4); d=ImageDraw.Draw(b)
    for x,c in((60,'#8dc0f7'),(200,'#b5b4ee'),(340,'#8dc0f7'),(480,'#b5b4ee')):  # neon hearts/flowers
        for a in range(0,360,4):
            r=math.radians(a); u=16*math.sin(r)**3; v=-(13*math.cos(r)-5*math.cos(2*r)-2*math.cos(3*r)-math.cos(4*r)); d.point([x+u,112+v],fill=h(c)); d.point([x+u+1,112+v],fill=h(c))
        glow(b,x,112,34,30,c,44,4)
    d=ImageDraw.Draw(b); grad(b,[(0,'#2b2f6e'),(1,'#11143c')],0,W,286,H); d=ImageDraw.Draw(b)
    for y,k in((286,0),(296,1),(312,2),(334,3),(364,4),(400,5)):
        for i in range(-12,12):
            if (i+k)%2: s0,s1=26+k*9,26+(k+1)*9; y2=[296,312,334,364,400,H][k]; d.polygon([(270+i*s0,y),(270+(i+1)*s0,y),(270+(i+1)*s1,y2),(270+i*s1,y2)],fill=h('#353a80'))
    def cab(x,c1,c2,scr,s=1.0):
        w=int(46*s); t=int(292-118*s); d.rectangle([x,t,x+w,296],fill=h(c1)); d.rectangle([x,t,x+3,296],fill=h(c2)); d.rectangle([x+w-3,t,x+w,296],fill=h('#0b0f30'))
        d.rectangle([x+3,t+4,x+w-3,t+17*s],fill=h(c2)); [d.rectangle([x+7+q*6,t+8,x+10+q*6,t+12],fill=h('#ffffff')) for q in range(int((w-12)/6))]
        d.rectangle([x+5,t+24*s,x+w-5,t+60*s],fill=h('#050820')); d.rectangle([x+7,t+26*s,x+w-7,t+58*s],fill=h(scr))
        for _ in range(12): d.rectangle([(qx:=rn.randint(x+8,x+w-11)),(qy:=rn.randint(int(t+27*s),int(t+54*s))),qx+2,qy+1],fill=h(rn.choice(['#ffd98a','#8dc0f7','#ffffff','#8ff0d8'])))
        d.polygon([(x,t+66*s),(x+w,t+66*s),(x+w+4,t+76*s),(x-4,t+76*s)],fill=h('#7285c0')); d.rectangle([x+10,t+60*s,x+11,t+68*s],fill=h('#c8d8ff')); d.ellipse([x+8,t+57*s,x+13,t+62*s],fill=h('#ff8a7a')); [d.ellipse([x+22+q*7,t+68*s,x+26+q*7,t+71*s],fill=h(cc)) for q,cc in enumerate(('#ffd98a','#8dc0f7'))]
        d.rectangle([x+w//2-8,t+90*s,x+w//2+8,t+106*s],fill=h('#0b0f30')); d.rectangle([x+w//2-1,t+94*s,x+w//2,t+99*s],fill=h('#ffd98a'))
    for x,a,c,q in((20,'#3560b8','#5b8ae0','#1b2f6c'),(78,'#5a5aa8','#8a8ad4','#2a1f5c'),(136,'#2a6a7a','#4f9fa8','#123a4a'),(362,'#5a5aa8','#8a8ad4','#1b2f6c'),(420,'#3560b8','#5b8ae0','#123a4a'),(478,'#2a6a7a','#4f9fa8','#2a1f5c')): cab(x,a,c,q); glow(b,x+23,226,34,30,'#8dc0f7',26,4); d=ImageDraw.Draw(b)
    save(b,'no/arcade_back')
    # hero cabinet: screen area (hole) is drawn live by the game
    m,d=L(100,164); d.rectangle([4,0,95,150],fill=h('#24439a')); d.rectangle([4,0,9,150],fill=h('#5b8ae0')); d.rectangle([90,0,95,150],fill=h('#14265e')); d.rectangle([10,4,89,20],fill=h('#e8f0ff')); 
    f=hydrangea(7,'sky',1); m.alpha_composite(f,(14,3)); m.alpha_composite(hydrangea(7,'deep',2),(70,3)); d=ImageDraw.Draw(m); d.rectangle([34,9,66,11],fill=h('#3560b8')); d.rectangle([38,14,62,15],fill=h('#8dc0f7'))
    d.rectangle([12,24,87,82],fill=h('#0b0f30')); d.rectangle([16,28,83,78],fill=h('#050820')); d.polygon([(4,86),(95,86),(99,102),(0,102)],fill=h('#7f93d0')); d.rectangle([0,102,99,108],fill=h('#33407c'))
    d.rectangle([26,84,28,94],fill=h('#e8f0ff')); d.ellipse([22,78,31,87],fill=h('#5b8ae0')); [d.ellipse([54+q*11,90,61+q*11,95],fill=h(c)) for q,c in enumerate(('#ffd98a','#8dc0f7','#e8f0ff'))]
    d.rectangle([34,118,66,142],fill=h('#14265e')); d.rectangle([44,124,45,132],fill=h('#ffd98a')); d.rectangle([54,124,55,132],fill=h('#ffd98a')); d.rectangle([0,150,99,163],fill=h('#14265e')); save(m,'no/cabinet')
if __name__=='__main__': city(); castle(); space(); beach(); winter(); battle(); garden(); arcade()
