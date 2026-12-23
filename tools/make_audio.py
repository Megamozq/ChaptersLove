"""Original score + sound effects, synthesised from scratch (no samples, no licences)."""
import numpy as np, subprocess, os, tempfile, wave
SR=32000; HERE=os.path.dirname(os.path.abspath(__file__)); rn=np.random.default_rng(7)
N={'C':0,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'Gb':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11}
def f(n): return 440*2**((N[n[:-1]]+12*(int(n[-1])+1)-69)/12)
class Song:
    def __init__(s,bpm,beats): s.b=60/bpm; s.n=int(beats*s.b*SR); s.L=np.zeros((s.n,2)); s.wet=np.zeros((s.n,2))
    def add(s,beat,x,pan=0,wet=.35):
        i=(int(beat*s.b*SR)+np.arange(len(x)))%s.n; g=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)]); y=x[:,None]*g
        np.add.at(s.L,i,y); np.add.at(s.wet,i,y*wet)
    def out(s,name,rt=2.4,gain=.8,lp=7000):
        m=int(rt*SR); ir=rn.standard_normal((m,2))*np.exp(-np.arange(m)/SR*6.9/rt)[:,None]; ir[:200]*=np.linspace(0,1,200)[:,None]
        k=s.n; IR=np.zeros((k,2)); q=min(m,k); IR[:q]=ir[:q]; fr=np.fft.rfftfreq(k,1/SR)[:,None]
        W=np.fft.irfft(np.fft.rfft(s.wet,axis=0)*np.fft.rfft(IR,axis=0)/(1+(fr/3200)**2),n=k,axis=0)
        W*=.5*np.sqrt(np.mean(s.L**2))/(np.sqrt(np.mean(W**2))+1e-9); y=s.L+W
        y=np.fft.irfft(np.fft.rfft(y,axis=0)/np.sqrt(1+(fr/lp)**6),n=k,axis=0); save(y,name,gain)
def save(y,name,gain=.8,kb=72):
    y=y/np.max(np.abs(y))*gain; p=os.path.join(HERE,'../src/assets',name+'.mp3'); os.makedirs(os.path.dirname(p),exist_ok=True)
    if y.ndim==1: y=np.stack([y,y],1)
    t=tempfile.mktemp('.wav'); w=wave.open(t,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',t,'-b:a',f'{kb}k',p],check=True); os.remove(t)
def T(d): return np.arange(int(d*SR))/SR
def piano(n,v=.5,d=3.2):
    q=f(n); t=T(d); x=0; dk=1.1+q/420
    for k in range(1,9):
        fk=q*k*np.sqrt(1+.0004*k*k)
        if fk>9000: break
        x=x+np.sin(2*np.pi*fk*t+k)*(1/k**1.55)*np.exp(-t*dk*(.55+k*.22))*(1 if k<5 else v)
    x+=.02*rn.standard_normal(len(t))*np.exp(-t*90); x*=np.minimum(1,t/.004)*np.minimum(1,(d-t)/.2); return x*v
def strings(n,v=.2,d=4):
    q=f(n); t=T(d); x=0; vib=1+.0028*np.sin(2*np.pi*5.1*t+q)*np.minimum(1,t/1.2)
    for dt in(-.0022,.0017,0):
        ph=2*np.pi*np.cumsum(q*(1+dt)*vib)/SR
        for k in range(1,7): x=x+np.sin(ph*k+dt*900)/k**1.7
    return x*v*.4*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.9)
def bell(n,v=.3,d=2.4):
    q=f(n); t=T(d); return v*(np.sin(2*np.pi*q*t)*np.exp(-t*2.6)+.35*np.sin(2*np.pi*q*3.01*t)*np.exp(-t*6)+.12*np.sin(2*np.pi*q*5.4*t)*np.exp(-t*12))*np.minimum(1,t/.003)
def pluck(n,v=.25,d=.5):
    q=f(n); t=T(d); x=sum(np.sin(2*np.pi*q*k*t)/k for k in(1,3,5,7) if q*k<9000); return x*v*np.exp(-t*8)*np.minimum(1,t/.004)
def pad(n,v=.12,d=8): return strings(n,v,d)*np.minimum(1,T(d)/2)
def bass(n,v=.4,d=1.2):
    t=T(d); q=f(n); return v*(np.sin(2*np.pi*q*t)+.3*np.sin(4*np.pi*q*t))*np.exp(-t*2.2)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.1)
def brush(v=.05,d=.12): t=T(d); x=rn.standard_normal(len(t)); return v*np.diff(x,prepend=0)*np.exp(-t*34)
# the couple's theme: E G A C B G / A G E ...
THEME=[(0,'E5',1.5),(1.5,'G5',.5),(2,'A5',2),(4,'G5',1),(5,'E5',1),(6,'D5',2),(8,'E5',1.5),(9.5,'C5',.5),(10,'D5',2),(12,'B4',1),(13,'C5',1),(14,'D5',2),
       (16,'E5',1.5),(17.5,'G5',.5),(18,'C6',2),(20,'B5',1),(21,'A5',1),(22,'G5',2),(24,'A5',1),(25,'G5',1),(26,'E5',1),(27,'D5',1),(28,'C5',4)]
CH=[('C3','G3','C4','E4'),('A2','E3','A3','C4'),('C3','G3','C4','E4'),('G2','D3','G3','B3'),('C3','G3','C4','E4'),('E3','G3','B3','E4'),('F2','C3','F3','A3'),('G2','D3','G3','B3')]
def ballad(name,bpm,st=0,mel=1,arp=(0,1,2,3,2,1,2,3),bells=0):
    s=Song(bpm,32)
    for i,c in enumerate(CH):
        c2=('C3','G3','C4','E4') if i==7 and 0 else c
        for j,k in enumerate(arp): s.add(i*4+j*.5,piano(c2[k],.24 if j else .34),-.25+.12*k,.4)
        if st:
            for q in c2[1:]: s.add(i*4,strings(q,st*.5,4*s.b+1),.3,.6)
    for b,n,d in THEME:
        if mel: s.add(b,piano(n,.5*mel,2.6),.12,.5)
        if st: s.add(b,strings(n,st,d*s.b+.8),.2,.7)
        if bells and b%4==0: s.add(b+.02,bell(n[:-1]+str(int(n[-1])+1),bells),-.4,.8)
    s.out('music/'+name,2.8,.72)
def main():
    ballad('opening',62); ballad('umbrella',56,.13,.9,(0,2,3,2,1,2,3,2)); ballad('ending',64,.24,.85,bells=.12)
    # waltz (3/4)
    s=Song(108,48); W=[('D3','A3','D4','Gb4'),('D3','A3','D4','Gb4'),('G2','B3','D4','G4'),('A2','A3','Db4','G4'),('B2','B3','D4','Gb4'),('E3','B3','E4','G4'),('A2','A3','Db4','G4'),('D3','A3','D4','Gb4')]*2
    M=[(0,'Gb5',2),(2,'A5',1),(3,'D6',3),(6,'B5',2),(8,'G5',1),(9,'E5',2),(11,'A5',1),(12,'Gb5',2),(14,'D5',1),(15,'G5',2),(17,'B5',1),(18,'A5',1),(19,'G5',1),(20,'E5',1),(21,'D5',3),
       (24,'Gb5',1),(25,'G5',1),(26,'A5',1),(27,'D6',2),(29,'E6',1),(30,'D6',2),(32,'B5',1),(33,'A5',3),(36,'B5',1),(37,'A5',1),(38,'Gb5',1),(39,'G5',2),(41,'E5',1),(42,'Db5',1),(43,'E5',1),(44,'G5',1),(45,'D5',3)]
    for i,c in enumerate(W):
        s.add(i*3,bass(c[0],.34,1)); s.add(i*3,piano(c[0],.35),-.2)
        for b in(1,2):
            for q in c[1:]: s.add(i*3+b,piano(q,.13,1.1),-.15,.4)
        for q in c[1:3]: s.add(i*3,strings(q,.07,3*s.b+.7),.35,.6)
    for b,n,d in M: s.add(b,strings(n,.26,d*s.b+.5),.15,.6); s.add(b,piano(n,.26,2),.1,.4)
    s.out('music/waltz',2.6,.72)
    # long distance: slow pads, answering bells left/right
    s=Song(60,32)
    for i,c in enumerate([('A2','E3','C4','G4'),('F2','C3','A3','E4'),('C3','G3','B3','E4'),('G2','D3','B3','D4')]):
        for q in c: s.add(i*8,pad(q,.2,10),0,.7)
    for b,n in((0,'E5'),(1.5,'G5'),(2,'A5'),(8,'C5'),(9.5,'E5'),(10,'G5'),(16,'E5'),(17.5,'G5'),(18,'B5'),(24,'D5'),(25.5,'G5'),(26,'A5')): s.add(b,bell(n,.3),-.6,.8); s.add(b+4,bell(n,.24),.6,.8)
    s.out('music/distance',3.4,.62)
    # cafe: warm lo-fi seventh chords
    s=Song(76,32); C=[('F2',('A3','C4','E4','G4')),('E2',('G3','B3','D4','G4')),('D2',('F3','A3','C4','E4')),('G2',('F3','B3','D4','E4')),('C3',('E3','G3','B3','D4')),('A2',('G3','C4','E4','B4')),('D2',('F3','A3','C4','E4')),('G2',('F3','A3','B3','E4'))]
    for i,(b,c) in enumerate(C):
        for o in(0,1.5,2.5): s.add(i*4+o,bass(b,.34,.9))
        for o,v in((0,.2),(1.66,.13),(3.0,.1)):
            for k,q in enumerate(c): s.add(i*4+o+k*.02,piano(q,v,2),-.2,.35)
        for o in range(4): s.add(i*4+o+.0,brush(.03+(o%2)*.05),.3,.1); s.add(i*4+o+.66,brush(.02),.35,.1)
    for b,n in((0,'G4'),(.66,'A4'),(1,'C5'),(2.66,'E5'),(4,'D5'),(6,'B4'),(8,'C5'),(8.66,'E5'),(9,'G5'),(11,'E5'),(12,'D5'),(14.66,'B4'),(16,'E5'),(17,'G5'),(17.66,'A5'),(18,'G5'),(20,'E5'),(22,'C5'),(24,'D5'),(24.66,'E5'),(25,'F5'),(27,'A5'),(28,'G5'),(30,'E5')): s.add(b,piano(n,.4,1.8),.2,.4)
    s.out('music/cafe',1.4,.66,4200)
    # skating: music box over strings
    s=Song(132,48); K=[('C3','E4','G4','C5'),('G2','D4','G4','B4'),('A2','E4','A4','C5'),('F2','C4','F4','A4')]*2
    for i,c in enumerate(K):
        for j,k in enumerate((1,2,3,2,3,2)): s.add(i*6+j,bell(c[k],.14,1.6),-.35,.6)
        s.add(i*6,bass(c[0],.3,1.6)); [s.add(i*6,strings(q,.08,6*s.b+.6),.3,.7) for q in c[1:]]
    for b,n in((0,'G5'),(3,'E6'),(5,'D6'),(6,'B5'),(9,'G5'),(12,'A5'),(14,'B5'),(15,'C6'),(17,'E6'),(18,'D6'),(21,'C6'),(24,'G5'),(26,'C6'),(27,'G6'),(29,'E6'),(30,'D6'),(33,'B5'),(36,'C6'),(38,'A5'),(39,'F6'),(41,'E6'),(42,'D6'),(45,'C6')): s.add(b,bell(n,.34),.2,.7)
    s.out('music/skating',2.4,.62)
    # playful NO-route tune
    s=Song(116,32); P=[('C3',('E4','G4','C5')),('A2',('E4','A4','C5')),('F2',('F4','A4','C5')),('G2',('D4','G4','B4'))]*2
    for i,(b,c) in enumerate(P):
        for o in(0,2): s.add(i*4+o,bass(b,.4,.5))
        for o in(1,3): [s.add(i*4+o,pluck(q,.1,.25),-.2,.2) for q in c]
        for o in range(8): s.add(i*4+o*.5,brush(.025+.03*(o%4==2)),.3,.05)
    for b,n in((0,'G5'),(.5,'E5'),(1,'G5'),(2,'C6'),(3,'B5'),(3.5,'A5'),(4,'A5'),(5,'E5'),(6,'A5'),(7,'G5'),(8,'F5'),(8.5,'A5'),(9,'C6'),(10,'A5'),(11,'F5'),(12,'G5'),(13,'D5'),(14,'G5'),(15,'B5'),(16,'C6'),(16.5,'G5'),(17,'E6'),(18,'D6'),(19,'C6'),(20,'A5'),(21,'C6'),(22,'E6'),(23,'C6'),(24,'D6'),(24.5,'C6'),(25,'A5'),(26,'F5'),(27,'A5'),(28,'B5'),(29,'D6'),(30,'G5')): s.add(b,pluck(n,.2,.55),.15,.35); s.add(b,bell(n,.08,.8),-.3,.4)
    s.out('music/playful',1.1,.55,8000)
    # --- ambience loops ---
    def nz(d,lo,hi):
        n=int(d*SR); F=np.fft.rfftfreq(n,1/SR); S=np.fft.rfft(rn.standard_normal((n,2)),axis=0); m=(1/(1+(lo/np.maximum(F,1))**4))*(1/(1+(F/hi)**4)); return np.fft.irfft(S*np.sqrt(m)[:,None],n=n,axis=0)
    d=14; t=T(d)[:,None]; lfo=lambda k,p=0:.5+.5*np.sin(2*np.pi*k*t/d+p); S=lambda x:x/np.max(np.abs(x))
    w=S(nz(d,90,480))*(.35+.65*lfo(2)*lfo(3,1)); cr=np.zeros_like(w); tt=T(.05)
    for q in(1.2,1.35,1.5,5.1,5.25,5.4,9.7,9.85,10.0): i=int(q*SR); cr[i:i+len(tt),int(q)%2]+=np.sin(2*np.pi*4100*tt)*np.sin(np.pi*tt/.05)*.07
    save(w+cr,'sound-effects/amb_night',.5,48)
    r=S(nz(d,700,7000))*.5+S(nz(d,200,900))*.18; dr=np.zeros_like(r)
    for _ in range(620): i=rn.integers(0,len(r)-900); x=T(.025); dr[i:i+len(x),rn.integers(0,2)]+=np.sin(2*np.pi*rn.uniform(900,3400)*x)*np.exp(-x*240)*rn.uniform(.03,.17)
    save(r+dr,'sound-effects/amb_rain',.6,64)
    m=np.zeros_like(r)
    for k in range(7): m+=S(nz(d,260+k*50,700+k*130))*(.2+.8*np.clip(np.sin(2*np.pi*(17+k*5)*t/d+k)*np.sin(2*np.pi*(2+k)*t/d+k*2),0,1))
    x=T(.5); 
    for q in(2.3,6.1,6.35,11.2): i=int(q*SR); m[i:i+len(x)]+=(np.sin(2*np.pi*2900*x)*np.exp(-x*16)*.9+np.sin(2*np.pi*4700*x)*np.exp(-x*26)*.5)[:,None]
    save(m,'sound-effects/amb_cafe',.4,48); save(S(nz(d,300,1100))*(.2+.8*lfo(2)*lfo(5,2)),'sound-effects/amb_winter',.5,48)
    # --- one-shots ---
    fx=lambda n,x,g=.7: save(x,'sound-effects/'+n,g,64)
    t=T(.045); fx('type',np.sin(2*np.pi*620*t)*np.exp(-t*90),.35)
    t=T(.18); fx('click',np.sin(2*np.pi*(520+900*t)*t)*np.exp(-t*26)+.4*np.sin(2*np.pi*1560*t)*np.exp(-t*40))
    def seq(ns,gap,ins,d): 
        o=np.zeros(int((gap*len(ns)+d)*SR)); 
        for i,n in enumerate(ns): x=ins(n); a=int(i*gap*SR); o[a:a+len(x)]+=x[:len(o)-a]
        return o
    fx('notify',seq(['E6','A6'],.11,lambda n:bell(n,.5,.9),.9)); fx('heart',seq(['C6','E6','G6','C7'],.07,lambda n:bell(n,.4,1.2),1.2)); fx('coin',seq(['B5','E6'],.07,lambda n:pluck(n,.4,.5),.5))
    fx('yes',seq(['C5','E5','G5','C6','E6','G6'],.09,lambda n:bell(n,.4,1.8),1.8)); fx('no',seq(['E5','D5','C5'],.13,lambda n:pluck(n,.4,.4),.4),.5)
    o=np.zeros(int(3.4*SR)); 
    for i,n in enumerate(['C5','D5','E5','G5','A5','C6','D6','E6','G6','A6','C7','D7','E7','G6','C7','E7']): x=bell(n,.2+.01*i,1.6); a=int((i*.105)*SR); o[a:a+len(x)]+=x[:len(o)-a]
    sw=nz(3.4,1800,8000)[:len(o),0]; tt=np.arange(len(o))/SR; fx('bloom',o+sw/np.max(np.abs(sw))*.16*np.sin(np.pi*np.clip(tt/2.6,0,1))**2,.6)
    t=T(.5); fx('clink',(np.sin(2*np.pi*3100*t)+.6*np.sin(2*np.pi*4870*t))*np.exp(-t*15),.4)
    t=T(.55); x=np.diff(rn.standard_normal(len(t)),prepend=0); fx('skate',x*np.sin(np.pi*t/.55)**2,.28)
    t=T(.28); x=np.diff(rn.standard_normal(len(t)),prepend=0); fx('slash',x*np.sin(np.pi*t/.28)*np.exp(-t*6)+.5*np.sin(2*np.pi*(900-2200*t)*t)*np.exp(-t*12),.5)
main()
