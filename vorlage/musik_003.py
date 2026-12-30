# Musik 003: Uhr-Ticktack, Moll, gezupfte Melodie, 103 BPM; Akzente an den Szenenwechseln
import numpy as np,wave
S=44100;D=28;N=D*S;o=np.zeros(N+S*3);r=np.random.RandomState(3)
def add(t,x,g):
    i=int(t*S)
    if 0<=i<N:o[i:i+len(x)]+=x[:len(o)-i]*g
def T(d):return np.arange(int(d*S))/S
hz=lambda m:440*2**((m-69)/12)
t=T(.28);kick=np.sin(2*np.pi*(46*t+8*(1-np.exp(-t*32))))*np.exp(-t*14)
def tock(f): t=T(.07);return np.sin(2*np.pi*f*t)*np.exp(-t*70)
t=T(.16);brush=np.diff(r.randn(len(t)+1))*np.exp(-t*30)
def pluck(m,d=.6): t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(4+3.5*k))/k**1.3 for k in range(1,6))*np.minimum(1,t*500)
def bass(m,d=.4): t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t*200)
B=28/48;ch=[(50,62,65,69),(46,62,65,70),(53,60,65,69),(48,60,64,67)]
mel=[3,None,2,1,None,2,3,1]
for b in range(12):
    q=b*4*B;C=ch[b%4]
    for i in range(4):
        if b==11 and i>1:break
        add(q+i*B,tock(1900 if i%2==0 else 1400),.16);add(q+(i+.5)*B,tock(1100),.06)
        if i%2==0:add(q+i*B,kick,.55)
        else:add(q+i*B,brush,.12)
        add(q+i*B,bass(C[0]-12*(C[0]>52) if i%2==0 else C[0]+7-12*(C[0]>46)),.34)
    for i in range(8):
        if b==11 and i>3:break
        m=mel[(i+b*3)%8]
        if m is not None:add(q+(i/2+(.08 if i%2 else 0))*B,pluck(C[m]+12),.17)
for m in(62,65,69,74):add(46*B,pluck(m,1.4),.16)
for s in(3,10,16.5,24):
    t=T(.4);w=np.cumsum(r.randn(len(t)));w-=np.convolve(w,np.ones(200)/200,'same');add(s-.35,w/abs(w).max()*np.sin(np.pi*t/.4)**2,.22)
t=T(.7);add(5.3,np.sin(2*np.pi*(900*t-520*t*t))*np.exp(-t*2.5)*np.minimum(1,(.7-t)*20),.12) # Blatt faellt
o=np.tanh(o[:N]*1.1);o*=.8/abs(o).max();o[-S//2:]*=np.linspace(1,0,S//2)
w=wave.open("a.wav","wb");w.setparams((1,2,S,0,"NONE",""));w.writeframes((o*32767).astype("<i2").tobytes())
