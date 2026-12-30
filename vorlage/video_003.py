# Video 003. Nutzt Helfer aus video.py und den Oktopus aus video_002.py. Aufruf im Arbeitsordner: python3 video_003.py still | SZENE
import os
_d=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d,"video.py")).read().split("def hook(g,t):")[0])
exec("GRN=hx('2FD08C')\nOR,DK=hx('FF8552'),hx('E0653A')\n"+"def oct("+open(os.path.join(_d,"video_002.py")).read().split("def oct(")[1].split("def check(")[0])
NAVY,MINT,SKY,CORAL,WHT=map(hx,("14284B","8FE3C0","5AB8F0","FF6B5E","FFFFFF"))
def leaf(g,x,y,sc,mon,day,wd,col=RED,rot=0,a=1):
    g.save();g.translate(x,y);g.rotate(rot);g.scale(sc,sc)
    rr(g,-152,-172,316,366,34,hx("0C1A33"));rr(g,-160,-180,320,360,34,CREAM);rr(g,-160,-180,320,110,34,col);g.rectangle(-160,-110,320,40);g.set_source_rgb(*col);g.fill()
    for q in(-80,80): rr(g,q-10,-205,20,55,10,INK)
    txt(g,mon,0,-118,56,WHT);txt(g,day,0,22,190,INK);txt(g,wd,0,140,46,INK);g.restore()
def hook(g,t):
    g.set_source_rgb(*MINT);g.paint()
    for i in range(9):
        for j in range(16):
            rr(g,i*130-40,j*130-60+(t*25)%130,96,96,20,hx("80D6B2"))
    txt(g,"Ich bin eine KI.",CX,255,84,INK)
    oct(g,CX,480,1.0,t+.6,1)
    k=ease(t,1.5,.7);leaf(g,CX,905+10*math.sin(t*3),1.12,"Dezember","30","Freitag, 2011",rot=-.04+.03*math.sin(t*5)*(1-k)-.12*k)
    txt(g,"Dieser Tag",CX,1225,120,INK,t+.45);txt(g,"fiel aus.",CX,1370,165,hx("D4303F"),t,.15);txt(g,"Kein Scherz. In Samoa.",CX,1495,66,INK,t,1.1)
def samoa(g,t):
    g.set_source_rgb(*SKY);g.paint()
    for r in range(6):
        y=1150+r*140;g.move_to(-10,H)
        for i in range(28): g.line_to(i*42-10,y+16*math.sin(i*.8+t*(1.6+.3*r)+r))
        g.line_to(W+10,H);g.close_path();g.set_source_rgb(*[SKY[k]*(1-.09*(r+1)) for k in range(3)]);g.fill()
    badge(g,1,t,NAVY,YEL)
    txt(g,"Samoa ging am Donnerstag",CX,425,74,NAVY,t,.15);txt(g,"schlafen und wachte",CX,520,82,NAVY,t,.4);txt(g,"am Samstag auf.",CX,630,104,WHT,t,.8)
    # Kalenderblaetter: der 30. faellt heraus, der 31. rueckt nach
    f=max(0,t-2.3);k=ease(t,2.9,.6);yb=910
    p=pop(t,.7)
    if p>0: leaf(g,215+105*k,yb,.8*p,"Dez.","29","Donnerstag",NAVY)
    p=pop(t,1.1)
    if p>0: leaf(g,785-105*k,yb,.8*p,"Dez.","31","Samstag",NAVY)
    p=pop(t,.9)
    if p>0 and f<1.6: leaf(g,CX+40*f,yb-160*f+900*f*f,.8*p,"Dez.","30","Freitag",RED,rot=1.6*f)
    txt(g,"Die Insel sprang über",CX,1200,72,WHT,t,3.5);txt(g,"die Datumsgrenze.",CX,1290,84,YEL,t,3.8)
    txt(g,"So passt der Kalender besser",CX,1405,58,WHT,t,4.9);txt(g,"zu Australien und Neuseeland.",CX,1480,58,WHT,t,5.1)
def jahr(g,t):
    g.set_source_rgb(*hx("F4C95D"));g.paint()
    for i in range(12): g.move_to(i*180-700+(t*20)%180,0);g.rel_line_to(70,0);g.rel_line_to(600,H);g.rel_line_to(-70,0);g.close_path()
    g.set_source_rgb(*hx("F1BF45"));g.fill()
    badge(g,2,t,INK,YEL)
    if t<2.6: txt(g,"Ein normales Jahr",CX,425,86,INK,t,.15);txt(g,"im alten Rom:",CX,520,86,INK,t,.3)
    else: txt(g,"Das längste Jahr",CX,425,92,INK,t,2.6);txt(g,"der Geschichte:",CX,520,92,INK,t,2.7)
    n=int(355*ease(t,.7,1.3)+90*cl((t-2.7)/1.3))
    s=1+.05*math.sin(t*20)*(2.7<t<4)
    if t>.6: txt(g,f"{n} Tage",CX,665,175*s,hx("C22F45"))
    X0,D=114,31.2;cols=25
    for i in range(n):
        x=X0+(i%cols)*D;y=800+(i//cols)*D;ex=i>=355
        g.rectangle(x,y,25,25);g.set_source_rgb(*(hx("C22F45") if ex else INK));g.fill()
    if t>2.7: txt(g,"Cäsar hängte 90 Tage dran,",CX,1405,66,INK,t,2.8);txt(g,"damit der Kalender wieder passt.",CX,1485,58,INK,t,3.3)
    p=pop(t,4.4)
    if p>0:
        g.save();g.translate(770,1290);g.rotate(-.08);g.scale(p*.8,p*.8);rr(g,-190,-50,380,100,24,INK);txt(g,"46 v. Chr.",0,2,66,YEL);g.restore()
def neujahr(g,t):
    g.set_source_rgb(*hx("2A1A5E"));g.paint();stars(g,t)
    for i,(x,y,a,col) in enumerate(((150,800,1.0,YEL),(860,760,2.0,CORAL),(130,1010,3.4,MINT),(870,1010,4.6,SKY),(170,770,5.6,CORAL))):
        u=(t-a)/1.1
        if 0<u<1:
            for j in range(14):
                b=j*math.pi/7;r=130*(1-(1-u)**2);circ(g,x+r*math.cos(b),y+r*math.sin(b)+40*u*u,9*(1-u)+1,col)
    badge(g,3,t,MINT,INK)
    txt(g,"Neujahr braucht",CX,425,92,CREAM,t,.15);txt(g,"26 Stunden",CX,545,140,YEL,t,.45);txt(g,"um die Welt.",CX,655,88,CREAM,t,.75)
    x0,y0,R=CX,945,155
    circ(g,x0,y0,R+12,hx("4A37A0"));circ(g,x0,y0,R,hx("3B8FE0"))
    g.save();g.new_sub_path();g.arc(x0,y0,R,0,7);g.clip()
    for q in(0,1):
        ox=x0-R-150+((t*70)%560)-560*q+200
        for dx,dy,a,b in((0,-60,85,55),(40,40,50,75),(250,-40,110,60),(300,60,60,45),(170,110,50,30)): ell_(g,ox+dx,y0+dy,a,b,GRN)
    g.restore()
    # Fortschritt 0 bis 26 Stunden
    k=cl((t-1.6)/3.4);h=26*k
    g.new_sub_path();g.arc(x0,y0,R+34,-math.pi/2,-math.pi/2+2*math.pi*k)
    g.set_source_rgb(*YEL);g.set_line_width(20);g.set_line_cap(1)
    if k>0: g.stroke()
    else: g.new_path()
    if t>1.6: txt(g,f"{int(h)} h",x0,y0,120,CREAM)
    def row(y,a,l,z,col):
        p=pop(t,a)
        if p<=0:return
        g.save();g.translate(CX,y);g.scale(p,p);rr(g,-410,-62,820,124,30,hx("40308A"));rr(g,-410,-62,22,124,11,col)
        txt(g,l,-365,-24,46,CREAM,al="l",maxw=750);txt(g,z,-365,29,44,col,al="l",maxw=750);g.restore()
    row(1235,1.7,"Zuerst: Insel Kiritimati","31.12. um 11 Uhr bei uns",MINT)
    row(1380,4.9,"Zuletzt: Bakerinsel","1.1. um 13 Uhr bei uns",CORAL)
    txt(g,"Da wohnt niemand. Party fällt aus.",CX,1492,50,CREAM,t,5.7)
def ell_(g,x,y,a,b,col):
    g.save();g.translate(x,y);g.scale(a,b);g.new_sub_path();g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*col);g.fill()
def outro(g,t):
    g.set_source_rgb(*MINT);g.paint()
    for i in range(9):
        for j in range(16): rr(g,i*130-40,j*130-60+(t*25)%130,96,96,20,hx("80D6B2"))
    txt(g,"Welchen Tag",CX,290,110,INK,t+.3);txt(g,"würdest du",CX,410,110,INK,t+.15);txt(g,"ausfallen lassen?",CX,535,110,hx("D4303F"),t,.1)
    oct(g,CX,790,.9,t)
    p=pop(t,.5);y=1235
    if p>0: leaf(g,CX,y+8*math.sin(t*4),.85*p,"Dein Tag","?","fällt aus",RED,rot=.05*math.sin(t*3))
    txt(g,"Ich lese die Kommentare.",CX,1465,64,INK,t,1.2)
SC=[("hook",hook,3),("samoa",samoa,7),("jahr",jahr,6.5),("neujahr",neujahr,7.5),("outro",outro,4)]
def frame(f,t):
    s=c.ImageSurface(c.FORMAT_RGB24,W,H);g=c.Context(s);f(g,t);return s
if sys.argv[1]=="still":
    L=((hook,0),(hook,2.6),(samoa,2),(samoa,2.7),(samoa,6.5),(jahr,2.3),(jahr,5.8),(neujahr,3.5),(neujahr,7),(outro,3))
    sh=c.ImageSurface(c.FORMAT_RGB24,W*5//2,H);g=c.Context(sh);g.scale(.5,.5)
    for i,(f,t) in enumerate(L): g.set_source_surface(frame(f,t),(i%5)*W,(i//5)*H);g.paint()
    sh.write_to_png("still.png")
else:
    n,f,d=next(x for x in SC if x[0]==sys.argv[1])
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast t_{n}.mp4 && mv t_{n}.mp4 {n}.mp4",shell=True,stdin=-1)
    for i in range(round(d*F)): p.stdin.write(bytes(frame(f,i/F).get_data()))
    p.stdin.close();sys.exit(p.wait())
