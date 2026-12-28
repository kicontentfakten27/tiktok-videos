import numpy as np,wave
S=44100;N=int(28.8*S);o=np.zeros(N+S*2);r=np.random.RandomState(1)
def add(t,x,g):
    i=int(t*S);o[i:i+len(x)]+=x[:len(o)-i]*g
def T(d):return np.arange(int(d*S))/S
t=T(.3);kick=np.sin(2*np.pi*(45*t+9*(1-np.exp(-t*30))))*np.exp(-t*14)
t=T(.05);hat=np.diff(r.randn(len(t)+1))*np.exp(-t*90)
t=T(.18);clap=np.diff(r.randn(len(t)+1))*np.exp(-t*28)
def pl(m,d=.5):
    t=T(d);f=440*2**((m-69)/12);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+3*k))/k for k in(1,2,3))*np.minimum(1,t*300)
ch=[(57,60,64,67),(53,57,60,64),(48,55,60,64),(55,59,62,67)]
for b in range(12):
    q=b*2.4;C=ch[b%4]
    for i in range(4):
        if b<11 or i<1:add(q+i*.6,kick,.55)
        if i%2 and b<11:add(q+i*.6,clap,.09)
    for i in range(8):
        if b<11:add(q+i*.3+.15*(i%2==9),hat,.05)
        if b<11:add(q+i*.3,pl(C[(i*3)%4]+12),.13)
        if i in(0,3,6) and b<11:add(q+i*.3,pl(C[0]-12,.6),.3)
    if b==11:
        for m in C:add(q,pl(m+12,1.8),.14)
for s in(2.4,9.6,16.8,24):
    t=T(.4);w=np.cumsum(r.randn(len(t)));w-=np.convolve(w,np.ones(200)/200,'same');add(s-.35,w/abs(w).max()*np.sin(np.pi*t/.4)**2,.25)
o=np.tanh(o[:N]*1.1);o*=.8/abs(o).max();o[-S:]*=np.linspace(1,0,S)
w=wave.open("a.wav","wb");w.setparams((1,2,S,0,"NONE",""));w.writeframes((o*32767).astype("<i2").tobytes())
