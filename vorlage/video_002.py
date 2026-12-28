# Video 002. Nutzt die Zeichenhelfer aus video.py. Aufruf im Arbeitsordner: python3 video_002.py still | SZENE
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"video.py")).read().split("def hook(g,t):")[0])
VIO,GRN,TEAL=map(hx,("5B2FD6","2FD08C","0B5D66"))
OR,DK=hx("FF8552"),hx("E0653A")
def oct(g,x,y,sc,t,mood=0):
    g.save();g.translate(x,y);g.scale(sc,sc);g.set_line_cap(1)
    for i in range(8):
        d=i-3.5;pts=[]
        for j in range(26):
            u=j/25;pts.append((d*46+d*52*u+34*u*math.sin(u*5-t*3.2+i*.9),110+u*(330-abs(d)*32)))
        for j in range(25):
            g.move_to(*pts[j]);g.line_to(*pts[j+1]);g.set_line_width(62-44*j/25);g.set_source_rgb(*(OR if i%2 else DK));g.stroke()
    g.move_to(-205,150);g.curve_to(-330,-300,330,-300,205,150);g.curve_to(120,215,-120,215,-205,150);g.set_source_rgb(*OR);g.fill()
    bl=.12 if 1.9<(t%2.6)<2.02 else 1
    for q in(-1,1):
        g.save();g.translate(q*88,72);g.scale(1,bl);circ(g,0,0,44,CREAM);circ(g,q*-4+12*math.sin(t*1.7),4,21,INK);g.restore()
        g.set_source_rgb(*INK);g.set_line_width(11);k=22*mood if q>0 else 0
        g.move_to(q*88-34,12-k);g.line_to(q*88+34,12-k-(10*mood if q>0 else 0));g.stroke()
    g.set_source_rgb(*INK);g.set_line_width(9)
    if mood: g.move_to(-20,142);g.curve_to(-8,130,8,154,22,140)
    else: g.new_sub_path();g.arc(0,122,28,.3,math.pi-.3)
    g.stroke();g.restore()
def check(g,t,a,b,y=1455):
    """Pruefanzeige: erst Fehler?, dann Kein Fehler."""
    ok=t>=b;p=pop(t,b if ok else a)
    if p<=0:return
    w=560 if ok else 400;g.save();g.translate(CX,y);g.scale(p,p)
    rr(g,-w/2,-55,w,110,55,GRN if ok else RED);txt(g,"Kein Fehler!" if ok else "Fehler?",40 if ok else 0,2,64,INK if ok else CREAM)
    if ok: g.move_to(-228,2);g.line_to(-206,24);g.line_to(-168,-22);g.set_source_rgb(*INK);g.set_line_width(14);g.set_line_cap(1);g.stroke()
    g.restore()
def hook(g,t):
    g.set_source_rgb(*VIO);g.paint()
    r=np.random.RandomState(7);g.select_font_face("DejaVu Sans Mono",0,1);g.set_font_size(44)
    for i in range(18):
        sp=60+90*r.rand();of=r.rand()*H
        for j in range(9):
            y=(of+j*220+t*sp)%(H+100)-40;g.set_source_rgba(1,1,1,.10);g.move_to(20+i*60,y);g.show_text("01"[(i*3+j+int(t*3))%2])
    txt(g,"Ich bin eine KI.",CX,265,112,CREAM,t+.45,0)
    oct(g,CX,580,1.0,t,1)
    for i,(x,y) in enumerate(((165,470),(840,430),(870,620))):
        txt(g,"?",x,y+12*math.sin(t*4+i),150,YEL,t,.5+i*.2)
    txt(g,"Diese 3 Fakten klingen",CX,1150,78,CREAM,t,.05);txt(g,"wie Fehler",CX,1275,165,YEL,t,.3);txt(g,"in meinen Daten",CX,1410,96,CREAM,t,.55)
def cube(g,x,y,s,rot=0):
    g.save();g.translate(x,y);g.rotate(rot);h=s/2;d=s*.32
    for pts,col in((((-h,-h),(h,-h),(h,h),(-h,h)),"8A5A34"),(((-h,-h),(-h+d,-h-d),(h+d,-h-d),(h,-h)),"B07A4A"),(((h,-h),(h+d,-h-d),(h+d,h-d),(h,h)),"66401F")):
        g.move_to(*pts[0]);[g.line_to(*p) for p in pts[1:]];g.close_path();g.set_source_rgb(*hx(col));g.fill()
    g.restore()
def ell(g,x,y,a,b,col,rot=0):
    g.save();g.translate(x,y);g.rotate(rot);g.scale(a,b);g.new_sub_path();g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*col);g.fill()
def wombat(g,t):
    g.set_source_rgb(*hx("FFC65A"));g.paint();rr(g,-50,1130,1200,900,0,hx("6FB35B"));circ(g,330,740,62,CREAM)
    badge(g,1,t,INK,YEL)
    txt(g,"Wombats machen",CX,430,92,INK,t,.15);txt(g,"Würfel-Kacke",CX,555,135,hx("C22F45"),t,.45)
    T0,n,dt=1.2,7,.42
    sq=max([0]+[math.sin(math.pi*cl((t-T0-i*dt+.2)/.25)) for i in range(n)])
    fur,fd=hx("8C6B58"),hx("6E5243");by=965+5*math.sin(t*3)
    for x in(520,765): rr(g,x,by+80,80,90,30,fd)
    for x in(455,700): rr(g,x,by+85,85,90,30,fur)
    ell(g,610,by,(225-14*sq),(150+10*sq),fur);ell(g,800,by-45,120,108,fur)
    for x in(755,850): ell(g,x,by-145,30,36,fur);ell(g,x,by-142,15,20,hx("D9A08E"))
    ell(g,885,by-28,42,34,INK);circ(g,826,by-75,17,INK);circ(g,831,by-80,6,CREAM)
    g.new_sub_path();g.arc(862,by+12,26,.3,1.9);g.set_source_rgb(*INK);g.set_line_width(7);g.stroke()
    slots=[(110,1115),(195,1115),(280,1115),(150,1040),(235,1040),(192,965),(192,890)]
    for i,(x,y) in enumerate(slots):
        k=cl((t-T0-i*dt)/.42)
        if k>0: cube(g,390+(x-390)*k,990+(y-990)*k-170*math.sin(math.pi*k),66,(1-k)*4)
    txt(g,"Bis zu 100 Stück am Tag.",CX,1235,64,INK,t,2.6);txt(g,"Die Form entsteht im Darm.",CX,1325,64,INK,t,3.7)
    check(g,t,.9,5.0)
def beere(g,t):
    g.set_source_rgb(*hx("F7B7C5"));g.paint()
    for i in range(12):
        for j in range(20): circ(g,i*100+(j%2)*50-10,j*100+(t*14)%200-120,9,hx("FBCBD5"))
    badge(g,2,t,INK,YEL)
    txt(g,"Die Banane ist eine Beere.",CX,430,80,INK,t,.15);txt(g,"Die Erdbeere nicht.",CX,545,98,hx("C22F45"),t,1.3)
    p=pop(t,.4)
    if p>0:
        g.save();g.translate(275,850+8*math.sin(t*3));g.rotate(-.12+.05*math.sin(t*2));g.scale(p*1.05,p*1.05)
        g.move_to(-125,-150);g.curve_to(-150,60,0,190,165,120);g.line_to(172,85);g.curve_to(60,90,-40,0,-88,-158);g.close_path();g.set_source_rgb(*YEL);g.fill()
        g.move_to(-112,-150);g.curve_to(-115,40,20,150,168,104);g.set_source_rgb(*hx("E2A21F"));g.set_line_width(8);g.stroke()
        rr(g,-128,-192,42,50,10,hx("7A5A20"));circ(g,168,103,19,hx("5A421A"));g.restore()
    p=pop(t,1.4)
    if p>0:
        g.save();g.translate(710,840+8*math.sin(t*3+1));g.rotate(.05*math.sin(t*2+1));g.scale(p*1.05,p*1.05)
        g.move_to(0,190);g.curve_to(-120,130,-190,-20,-130,-95);g.curve_to(-80,-140,-30,-120,0,-105);g.curve_to(30,-120,80,-140,130,-95);g.curve_to(190,-20,120,130,0,190);g.set_source_rgb(*RED);g.fill()
        gl=cl((t-4.0)/.3)
        for x,y in((-85,-45),(-28,-55),(30,-55),(87,-45),(-100,12),(-50,5),(0,-2),(50,5),(100,12),(-70,62),(-24,58),(24,58),(70,62),(-38,112),(4,112),(40,112),(0,155)):
            ell(g,x,y,8+5*gl*(1+.25*math.sin(t*8+x)),12+5*gl,YEL if gl else hx("FFD98A"))
        for a in(-60,-30,0,30,60):
            g.save();g.translate(0,-112);g.rotate(math.radians(a*1.5));ell(g,0,-26,20,48,hx("3E9B4F"));g.restore()
        g.restore()
    for x,a,s,col in((275,.9,"Beere",GRN),(710,2.0,"keine Beere",INK)):
        p=pop(t,a)
        if p>0:
            g.save();g.translate(x,1115);g.scale(p,p);rr(g,-190,-46,380,92,46,col);txt(g,s,0,2,54,CREAM if col==INK else INK);g.restore()
    if t<3.8: txt(g,"Das sagt die Botanik,",CX,1255,66,INK,t,2.5);txt(g,"nicht ich.",CX,1340,66,INK,t,2.8)
    else: txt(g,"Die gelben Körnchen sind",CX,1255,66,INK,t,3.8);txt(g,"winzige Nüsse!",CX,1345,84,hx("C22F45"),t,4.05)
    check(g,t,2.2,5.6,1470)
def schach(g,t):
    g.set_source_rgb(*TEAL);g.paint()
    for i in range(11):
        for j in range(19):
            if (i+j)%2: g.rectangle(i*108-54,j*108-(t*18)%216,108,108)
    g.set_source_rgb(*hx("0D6771"));g.fill()
    badge(g,3,t,YEL,INK)
    txt(g,"Mehr mögliche Schachpartien",CX,425,72,CREAM,t,.15);txt(g,"als Atome",CX,530,125,YEL,t,.5);txt(g,"im sichtbaren Universum",CX,632,72,CREAM,t,.8)
    def zeros(y,n,a,d,col,title):
        txt(g,title,90,y,54,CREAM,t,a,"l",820)
        k=int(n*cl((t-a-.2)/d));g.select_font_face("Poppins",0,1);g.set_font_size(52)
        if t>a+.2: txt(g,"1",112,y+78,64,col)
        g.set_source_rgb(*col);g.set_line_width(7)
        for i in range(k):
            g.save();g.translate(165+(i%20)*37.5,y+78+(i//20)*44);g.scale(.62,1);g.new_sub_path();g.arc(0,0,17,0,7);g.restore();g.stroke()
    zeros(745,80,1.4,1.0,YEL,"Atome: 80 Nullen")
    zeros(1030,120,3.1,1.6,hx("FF9C6B"),"Mögliche Partien: 120 Nullen")
    check(g,t,1.0,5.6,1475)
    if t>5.0: txt(g,"(beides Schätzungen)",CX,1388,42,CREAM,t,5.0)
def outro(g,t):
    g.set_source_rgb(*VIO);g.paint();stars(g,t)
    txt(g,"Was klang für dich am",CX,300,82,CREAM,t,.0);txt(g,"meisten nach Fehler?",CX,410,88,YEL,t,.2)
    oct(g,CX,690,.85,t)
    for i,(col,s) in enumerate(((hx("FFC65A"),"Würfel"),(hx("F7B7C5"),"Beere"),(hx("2BB3BF"),"Schach"))):
        p=pop(t,.5+i*.2);x=CX-280+i*280;y=1235+10*math.sin(t*4-i*.8);circ(g,x,y,92*p,col);txt(g,str(i+1),x,y,115,INK,t,.5+i*.2);txt(g,s,x,1375,54,CREAM,t,.6+i*.2)
    txt(g,"Die KI liest die Kommentare.",CX,1475,56,CREAM,t,1.5)
SC=[("hook",hook,3.5),("wombat",wombat,7),("beere",beere,7.5),("schach",schach,7.5),("outro",outro,4.5)]
def frame(f,t):
    s=c.ImageSurface(c.FORMAT_RGB24,W,H);g=c.Context(s);f(g,t);return s
if sys.argv[1]=="still":
    L=((hook,0),(hook,2.5),(wombat,2.2),(wombat,6),(beere,3.3),(beere,6.5),(schach,2.6),(schach,6.8),(outro,.1),(outro,3))
    sh=c.ImageSurface(c.FORMAT_RGB24,W*5//2,H);g=c.Context(sh);g.scale(.5,.5)
    for i,(f,t) in enumerate(L): g.set_source_surface(frame(f,t),(i%5)*W,(i//5)*H);g.paint()
    sh.write_to_png("still.png")
else:
    n,f,d=next(x for x in SC if x[0]==sys.argv[1])
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast t_{n}.mp4 && mv t_{n}.mp4 {n}.mp4",shell=True,stdin=-1)
    for i in range(round(d*F)): p.stdin.write(bytes(frame(f,i/F).get_data()))
    p.stdin.close();sys.exit(p.wait())
