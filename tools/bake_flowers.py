"""Hydrangea sprite atlas used by the transition engine + ambient petals"""
from art import *
import json
def main():
    sizes=[7,11,16,23,32]; cols=list(HY); atlas=Image.new('RGBA',(68*10,sum(2*s+6 for s in sizes)+30)); meta={'heads':[],'leaves':[],'florets':[]}; y=0
    for si,s in enumerate(sizes):
        for ci,c in enumerate(cols):
            for v in range(2):
                f=hydrangea(s,c,si*31+ci*7+v*3+2); x=(ci*2+v)*68; atlas.paste(f,(x,y)); meta['heads'].append([x,y,f.width,f.height,si,ci])
        y+=2*s+6
    x=0
    for i,n in enumerate((14,20,28,40)):
        for t in (0,1): l=leaf(n,t); atlas.paste(l,(x,y)); meta['leaves'].append([x,y,l.width,l.height,i]); x+=n+2
    for ci,c in enumerate(cols):
        for r in (0,1):
            for sz in (2,3):
                f=Image.new('RGBA',(9,9)); floret(f,4,4,sz,HY[c],2+(c!='white' and r),r*math.pi/4); atlas.paste(f,(x,y)); meta['florets'].append([x,y,9,9,ci,sz]); x+=10
    os.makedirs(AS+'flowers',exist_ok=True); atlas.save(AS+'flowers/hydrangeas.png'); json.dump(meta,open(HERE+'/../src/data/flowers.json','w'),separators=(',',':'))
main()
