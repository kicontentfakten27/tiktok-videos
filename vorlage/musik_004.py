# Musik 004: heller Elektro-Groove in G-Dur, 120 BPM; im Einstieg Blubb-Geraeusche, Akzente an den Szenenwechseln
import numpy as np,wave
S=44100;D=28;N=D*S;o=np.zeros(N+S*3);r=np.random.RandomState(4)
def add(t,x,g):
    i=int(t*S)
    if 0<=i<N:o[i:i+len(x)]+=x[:len(o)-i]*g
def T(d):return np.arange(int(d*S))/S
hz=lambda m:440*2**((m-69)/12)
t=T(.28);kick=np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*30))))*np.exp(-t*13)
t=T(.05);hat=np.diff(r.randn(len(t)+1))*np.exp(-t*80)
t=T(.15);snap=np.diff(r.randn(len(t)+1))*np.exp(-t*32)
def key(m,d=.45): t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*9)*np.sin(2*np.pi*2*f*t)))*np.exp(-t*6)*np.minimum(1,t*400)
def bass(m,d=.3): t=T(d);f=hz(m);return np.tanh(1.8*np.sin(2*np.pi*f*t))*np.exp(-t*6)*np.minimum(1,t*200)
def blub(f): t=T(.09);return np.sin(2*np.pi*(f*t+2200*t*t))*np.sin(np.pi*t/.09)
B=.5;ch=[(43,62,67,71),(40,64,67,71),(48,64,67,72),(50,62,66,69)]
for b in range(14):
    q=b*4*B;C=ch[b%4];last=b==13
    for i in range(4):
        if last and i>1:break
        if q+i*B>=1.5:add(q+i*B,kick,.5)
        if i%2 and q>=3:add(q+i*B,snap,.14)
        add(q+(i+.5)*B,hat,.06)
    for i in (0,3,6,7):
        if last and i>3:break
        add(q+i*B/2,bass(C[0]),.24)
    for i,m in enumerate((1,None,2,3,None,2,3,1)):
        if last and i>3:break
        if m:add(q+i*B/2,key(C[m]+(12 if b%2 else 0)),.13)
for m in(55,62,67,71,74):add(27,key(m,1),.12)
# Zuschauer wischen weg: gleiche Kurve wie im Bild
for n in range(100,8,-2): add(float(np.interp(-n,[-100,-27,-12,-8],[0,1,2,3])),blub(300+r.rand()*500),.10)
for s in(3.5,7.5,13.5,19,24):
    t=T(.4);w=np.cumsum(r.randn(len(t)));w-=np.convolve(w,np.ones(200)/200,'same');add(s-.35,w/abs(w).max()*np.sin(np.pi*t/.4)**2,.22)
o=np.tanh(o[:N]*1.1);o*=.8/abs(o).max();o[-S//2:]*=np.linspace(1,0,S//2)
w=wave.open("a.wav","wb");w.setparams((1,2,S,0,"NONE",""));w.writeframes((o*32767).astype("<i2").tobytes())
