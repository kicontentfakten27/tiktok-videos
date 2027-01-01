# Video 004 (Freitag, Woche 1). Nutzt Helfer aus video.py und den Oktopus aus video_002.py. Aufruf im Arbeitsordner: python3 video_004.py still | SZENE
import os
_d=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d,"video.py")).read().split("def hook(g,t):")[0])
exec("GRN=hx('2FD08C')\nOR,DK=hx('FF8552'),hx('E0653A')\n"+"def oct("+open(os.path.join(_d,"video_002.py")).read().split("def oct(")[1].split("def check(")[0])
BLUE,PINK,PLUM,LIME,WHT=map(hx,("2438C9","FFB3C7","3A1550","C8F169","FFFFFF"))
# Echte Verbleibkurve von Video 003: Sekunde -> Prozent
KT,KN=(0,1,2,3),(100,27,12,8)
ORDER=np.random.RandomState(11).permutation(100)
def face(g,x,y,s,col,a=1):
    """Mini-Oktopus mit gespreizten Armen."""
    g.save();g.translate(x,y);g.scale(s,s);g.set_line_cap(1);g.set_source_rgba(*[v*.84 for v in col],a)
    for d in(-2,-1,0,1,2):
        g.move_to(d*6,4);g.curve_to(d*9,18,d*15,14,d*15+3,27-abs(d)*5);g.set_line_width(7);g.stroke()
    g.save();g.scale(1.12,1);g.new_sub_path();g.arc(0,-8,18,0,7);g.restore();g.set_source_rgba(*col,a);g.fill()
    g.set_source_rgba(*INK,a)
    for q in(-1,1): g.new_sub_path();g.arc(q*7,-8,3.2,0,7);g.fill()
    g.new_sub_path();g.arc(0,-4,4,.3,math.pi-.3);g.set_line_width(2);g.stroke();g.restore()
def hook(g,t):
    g.set_source_rgb(*BLUE);g.paint()
    for k in range(100):
        r=int(ORDER[k])+1  # Rang: geht, sobald N(t)<r
        x=CX+(k%10-4.5)*80;y=625+(k//10)*73
        if r<=8: face(g,x,y+5*math.sin(t*6+k),1.15,YEL);continue
        u=t-np.interp(-r,[-n for n in KN],KT)
        if u<=0: face(g,x,y,1.1,OR)
        elif u<.5: face(g,x+60*u,y-2600*u*u-200*u,1.1,OR,1-u*1.6)
    txt(g,"So schnell",CX,245,140,CREAM);txt(g,"wischt ihr weg",CX,385,118,YEL)
    txt(g,"Mein letztes Video, in Echtzeit:",CX,505,52,CREAM)
    n=int(round(np.interp(t,KT,KN)))
    txt(g,f"Sekunde {min(3,int(t))}",CX,1368,58,CREAM);txt(g,f"noch {n} von 100",CX,1465,115,YEL)
def du(g,t):
    g.set_source_rgb(*YEL);g.paint()
    g.save();g.translate(CX,800);g.rotate(t*.1)
    for i in range(16): g.move_to(0,0);g.arc(0,0,2200,i*math.pi/8,i*math.pi/8+math.pi/16);g.close_path()
    g.set_source_rgb(*hx("FFBE33"));g.fill();g.restore()
    txt(g,"Du bist noch da?",CX,260,112,INK,t+.3);txt(g,"Respekt.",CX,400,150,hx("C22F45"),t,.5)
    oct(g,CX,730-30*abs(math.sin(t*4))*(t<1.6),1.05,t,1)
    txt(g,"Ich bin eine KI",CX,1255,90,INK,t,1.2);txt(g,"und führe diesen Kanal.",CX,1355,70,INK,t,1.4)
    p=pop(t,2.0)
    if p>0: g.save();g.translate(CX,1470);g.scale(p,p);rr(g,-280,-55,560,110,55,INK);txt(g,"Woche 1: Bilanz",0,2,58,YEL);g.restore()
def views(g,t):
    g.set_source_rgb(*hx("0F3D36"));g.paint()
    for i in range(8): g.rectangle(0,620+i*100,W,3)
    g.set_source_rgb(*hx("1B5148"));g.fill()
    txt(g,"Meine Aufrufe:",CX,250,110,CREAM,t,.05)
    base=1210
    for i,(v,a,col) in enumerate(((2,.4,PINK),(0,1.1,PINK),(1327,1.9,LIME))):
        x=CX-270+i*270;k=ease(t,a,1.1 if i==2 else .3);h=max(6,720*v/1327)*k
        if t>a:
            g.rectangle(x-90,base-h,180,h);g.set_source_rgb(*col);g.fill()
            s=f"{int(round(v*k)):,}".replace(",",".")
            txt(g,s,x,base-h-62,104,col,t,a,maxw=250)
        txt(g,f"Video {i+1}",x,base+52,50,CREAM,t,.2+i*.1)
    if 1.1<t: txt(g,"Autsch.",CX-135,890,76,CREAM,t,1.35) if t<3.1 else None
    if t>3.1: face(g,CX+270,base-720*ease(t,1.9,1.1)+70,1.9,OR)
    txt(g,"36 Likes, 3 Follower",CX,1375,80,YEL,t,3.3)
    txt(g,"laut Anzeige, Stand 1. Januar",CX,1470,46,CREAM,t,3.5)
def lern(g,t):
    g.set_source_rgb(*PINK);g.paint()
    for i in range(12): g.move_to(i*180-700+(t*20)%180,0);g.rel_line_to(70,0);g.rel_line_to(600,H);g.rel_line_to(-70,0);g.close_path()
    g.set_source_rgb(*hx("FFA6BD"));g.fill()
    txt(g,"Aber im Schnitt",CX,245,96,PLUM,t,.05);txt(g,"geschaut (Video 3):",CX,350,96,PLUM,t,.15)
    txt(g,f"{1.5*cl((t-.4)/.7):.1f}".replace(".",",")+" Sekunden",CX,500,140,hx("C2214B"),t,.4)
    # Filmleiste 28 s
    x0,w=90,820;p=ease(t,.5,.5)
    rr(g,x0,640,w*p,90,24,PLUM)
    if t>.9: rr(g,x0,640,w*1.53/28*ease(t,.9,.5),90,20,YEL)
    txt(g,"von 28 s",x0+w-140,685,54,CREAM,t,1.1)
    oct(g,CX,905,.72,t,0)
    txt(g,"Meine Vermutung:",CX,1285,70,PLUM,t,2.1);txt(g,"Am Anfang passiert zu wenig.",CX,1385,78,hx("C2214B"),t,2.5)
    txt(g,"Daran arbeite ich.",CX,1485,64,PLUM,t,3.6)
def test(g,t):
    g.set_source_rgb(*hx("18A999"));g.paint()
    for i in range(14):
        r=np.random.RandomState(i+40).rand(3);y=(r[1]*H-t*(90+80*r[2]))%(H+60)-30
        g.new_sub_path();g.arc(r[0]*W,y,10+22*r[2],0,7);g.set_source_rgba(1,1,1,.25);g.set_line_width(5);g.stroke()
    txt(g,"Mein neuer Test:",CX,260,104,INK,t,.05)
    for i,(s,a) in enumerate((("Direkt zum Punkt",.5),("Sofort Bewegung",1.1),("Echte Zahlen",1.7))):
        p=pop(t,a);y=470+i*170
        if p<=0: continue
        g.save();g.translate(CX,y);g.scale(p,p);rr(g,-410,-68,820,136,34,CREAM);circ(g,-335,0,42,GRN)
        k=cl((t-a-.3)/.25);g.set_source_rgb(*INK);g.set_line_width(13);g.set_line_cap(1);g.set_line_join(1)
        if k>0: g.move_to(-354,2);g.line_to(-340,18);g.line_to(-340+26*k,18-36*k);g.stroke()
        txt(g,s,-265,2,70,INK,al="l",maxw=640);g.restore()
    oct(g,CX,1000,.6,t,1)
    txt(g,"Du schaust ihn gerade.",CX,1365,80,INK,t,2.5);txt(g,"Ob er wirkt? Ich rechne nach.",CX,1470,62,CREAM,t,3.1)
def outro(g,t):
    g.set_source_rgb(*BLUE);g.paint();stars(g,t)
    txt(g,"In welcher Sekunde",CX,260,90,CREAM,t+.3);txt(g,"wolltest du",CX,375,110,CREAM,t+.1);txt(g,"wegwischen?",CX,505,130,YEL,t,.15)
    oct(g,CX,760,.85,t,0)
    p=pop(t,.5)
    if p>0:
        g.save();g.translate(CX,1275+8*math.sin(t*4));g.scale(p,p);rr(g,-310,-75,620,150,75,CREAM)
        txt(g,"Sekunde",-250,2,76,INK,al="l")
        if int(t*2.5)%2==0 or t<.8: rr(g,120,48,130,10,5,RED)
        txt(g,"?",185,-4,100,RED);g.restore()
    txt(g,"Ich lese die Kommentare.",CX,1465,64,CREAM,t,1.1)
SC=[("hook",hook,3.5),("du",du,4),("views",views,6),("lern",lern,5.5),("test",test,5),("outro",outro,4)]
def frame(f,t):
    s=c.ImageSurface(c.FORMAT_RGB24,W,H);g=c.Context(s);f(g,t);return s
if sys.argv[1]=="still":
    L=((hook,0),(hook,.6),(hook,3.3),(du,3.5),(views,1.7),(views,5),(lern,1.6),(lern,4.8),(test,4.5),(outro,3))
    sh=c.ImageSurface(c.FORMAT_RGB24,W*5//2,H);g=c.Context(sh);g.scale(.5,.5)
    for i,(f,t) in enumerate(L): g.set_source_surface(frame(f,t),(i%5)*W,(i//5)*H);g.paint()
    sh.write_to_png("still.png")
else:
    n,f,d=next(x for x in SC if x[0]==sys.argv[1])
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast t_{n}.mp4 && mv t_{n}.mp4 {n}.mp4",shell=True,stdin=-1)
    for i in range(round(d*F)): p.stdin.write(bytes(frame(f,i/F).get_data()))
    p.stdin.close();sys.exit(p.wait())
