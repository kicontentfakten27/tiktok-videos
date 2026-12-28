# Musik 002: 120 BPM, Dur, federnder Bass, Glockenmelodie; Akzente an den Szenenwechseln
import numpy as np,wave
S=44100;D=30;N=D*S;o=np.zeros(N+S*3);r=np.random.RandomState(2)
def add(t,x,g):
    i=int(t*S)
    if i<N:o[i:i+len(x)]+=x[:len(o)-i]*g
def T(d):return np.arange(int(d*S))/S
hz=lambda m:440*2**((m-69)/12)
t=T(.28);kick=np.sin(2*np.pi*(48*t+8*(1-np.exp(-t*32))))*np.exp(-t*15)
t=T(.06);shk=np.diff(r.randn(len(t)+1))*np.sin(np.pi*t/.06)**2
t=T(.15);snap=np.diff(r.randn(len(t)+1))*np.exp(-t*40)
def bell(m,d=.7): t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t+1.5*np.exp(-t*9)*np.sin(2*np.pi*f*3*t)))*np.exp(-t*6)*np.minimum(1,t*400)
def bass(m,d=.24): t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*np.sin(np.pi*np.minimum(1,t/d))**.5*np.exp(-t*4)
ch=[(48,64,67,72),(45,64,69,72),(53,65,69,72),(55,62,67,71)]
mel=[0,None,2,3,None,2,1,None]
for b in range(15):
    q=b*2;C=ch[b%4]
    if b<14 or 1:
        for i in range(4):
            if b==14 and i>1:break
            add(q+i*.5,kick,.55)
            if i%2:add(q+i*.5,snap,.12)
        for i in range(8):
            if b==14 and i>3:break
            add(q+i*.25+.0,shk,.05)
            if i in(0,3,4,6):add(q+i*.25,bass(C[0]-(0 if i<6 else 5)),.34)
            m=mel[(i+b)%8]
            if m is not None:add(q+i*.25,bell(C[1+m%3]+12),.15)
for m in(60,64,67,72,76):add(29-.0,bell(m+(0),1.0),.12)
for s in(3.5,10.5,18,25.5):
    t=T(.4);w=np.cumsum(r.randn(len(t)));w-=np.convolve(w,np.ones(200)/200,'same');add(s-.35,w/abs(w).max()*np.sin(np.pi*t/.4)**2,.22)
for s in(8.5,16.1,23.6): # Kein Fehler!
    add(s,bell(84,.5),.2);add(s+.1,bell(88,.7),.2)
o=np.tanh(o[:N]*1.1);o*=.8/abs(o).max();o[-S//2:]*=np.linspace(1,0,S//2)
w=wave.open("a.wav","wb");w.setparams((1,2,S,0,"NONE",""));w.writeframes((o*32767).astype("<i2").tobytes())
