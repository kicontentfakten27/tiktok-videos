import cairocffi as c, math, sys, subprocess, numpy as np
W,H,F=1080,1920,30
CX=500
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
CREAM,INK,YEL,RED=map(hx,("FFF3DC","1B1433","FFC93C","FF4D5E"))
cl=lambda x:max(0,min(1,x))
def ease(t,a,d=.4): x=cl((t-a)/d); return 1-(1-x)**3
def pop(t,a,d=.45):
    x=cl((t-a)/d)
    return 0 if x<=0 else 1+2.7*(x-1)**3+1.7*(x-1)**2
def txt(g,s,x,y,size,col,t=9,a=0,al="c",maxw=880):
    p=pop(t,a)
    if p<=0:return
    g.select_font_face("Poppins",c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD);g.set_font_size(size)
    e=g.text_extents(s)
    if e[2]>maxw: size*=maxw/e[2]; g.set_font_size(size); e=g.text_extents(s)
    g.save();g.translate(x,y);g.scale(p,p);g.set_source_rgb(*col)
    g.move_to(-e[2]/2-e[0] if al=="c" else -e[0],size*.35);g.show_text(s);g.restore()
def circ(g,x,y,r,col): g.new_sub_path();g.arc(x,y,max(r,0),0,7);g.set_source_rgb(*col);g.fill()
def rr(g,x,y,w,h,r,col):
    r=min(r,w/2,h/2)
    if w<=0:return
    g.new_sub_path()
    for px,py,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): g.arc(px,py,r,math.radians(a),math.radians(a+90))
    g.close_path();g.set_source_rgb(*col);g.fill()
def heart(g,x,y,s,col):
    g.save();g.translate(x,y);g.scale(s,s);g.move_to(0,.9);g.curve_to(-1.5,-.1,-.9,-1.1,0,-.4);g.curve_to(.9,-1.1,1.5,-.1,0,.9)
    g.restore();g.set_source_rgb(*col);g.fill()
def stars(g,t,n=70):
    r=np.random.RandomState(4).rand(n,3)
    for a,b,s in r: circ(g,a*W,b*H,1.5+3*s*(.7+.3*math.sin(t*3+a*40)),(.75,.7,.95))
def badge(g,n,t,bg,fg):
    p=pop(t,.05);circ(g,CX,270,82*p,bg)
    if p>0: txt(g,str(n),CX,272,110,fg,t,.05)
def hook(g,t):
    g.set_source_rgb(*YEL);g.paint()
    g.save();g.translate(CX,680);g.rotate(t*.12)
    for i in range(16):
        g.move_to(0,0);g.arc(0,0,2200,i*math.pi/8,i*math.pi/8+math.pi/16);g.close_path()
    g.set_source_rgb(*hx("FFB92E"));g.fill();g.restore()
    s=1.0+.05*math.sin(t*5.2)
    circ(g,CX,640,265*s,INK);txt(g,"3",CX,650,430*s,YEL)
    txt(g,"Fakten, die",CX,1060,140,INK,t,.15);txt(g,"gelogen",CX,1225,200,RED,t,.45);txt(g,"klingen",CX,1425,150,INK,t,.75)
def venus(g,t):
    g.set_source_rgb(*INK);g.paint();stars(g,t);badge(g,1,t,YEL,INK)
    txt(g,"Auf der Venus dauert",CX,430,78,CREAM,t,.25);txt(g,"1 Drehung länger",CX,535,100,YEL,t,.5);txt(g,"als 1 Jahr",CX,645,100,YEL,t,.8)
    k=cl((t-1.5)/3.6);day=243*k
    y0=960;R=205
    g.new_sub_path();g.arc(CX,y0,R,0,7);g.set_source_rgb(.36,.3,.55);g.set_line_width(5);g.set_dash([14,14]);g.stroke();g.set_dash([])
    circ(g,CX,y0,78+3*math.sin(t*4),YEL)
    a=-math.pi/2-2*math.pi*day/224.7;vx,vy=CX+R*math.cos(a),y0+R*math.sin(a)
    circ(g,vx,vy,60,hx("E99A5B"))
    b=-math.pi/2+2*math.pi*day/243
    g.move_to(vx,vy);g.line_to(vx+58*math.cos(b),vy+58*math.sin(b));g.set_source_rgb(*RED);g.set_line_width(14);g.set_line_cap(1);g.stroke()
    circ(g,vx+58*math.cos(b),vy+58*math.sin(b),13,RED)
    X=110;L=780
    for i,(n,m,col) in enumerate((("1 Jahr",225,YEL),("1 Drehung",243,RED))):
        y=1270+i*150;v=min(day,m)
        txt(g,n,X,y,50,CREAM,t,1.1+i*.15,"l")
        s=f"{int(round(v))} Tage"
        g.select_font_face("Poppins",0,c.FONT_WEIGHT_BOLD);g.set_font_size(50)
        if t>1.3+i*.15: txt(g,s,X+L-g.text_extents(s)[2],y,50,col,al="l")
        rr(g,X,y+38,L*ease(t,1.1+i*.15),34,17,hx("352B57"));rr(g,X,y+38,L*v/243,34,17,col)
def octo(g,t):
    g.set_source_rgb(*hx("0E8C93"));g.paint()
    for i in range(14):
        r=np.random.RandomState(i).rand(3);y=(r[1]*H-t*(90+80*r[2]))%(H+60)-30
        g.new_sub_path();g.arc(r[0]*W,y,10+22*r[2],0,7);g.set_source_rgba(1,1,1,.25);g.set_line_width(5);g.stroke()
    badge(g,2,t,CREAM,hx("0E8C93"))
    txt(g,"Ein Oktopus hat",CX,430,90,CREAM,t,.25);txt(g,"3 Herzen",CX,555,150,YEL,t,.55)
    y0=905+14*math.sin(t*2);s=max(.001,ease(t,.2,.6));col=hx("FF8552");dk=hx("E0653A")
    g.save();g.translate(CX,y0);g.scale(s,s)
    g.set_line_cap(1)
    for i in range(8):
        d=(i-3.5);x=d*46
        pts=[]
        for j in range(26):
            u=j/25;pts.append((x+d*52*u+34*u*math.sin(u*5-t*3.2+i*.9),110+u*(330-abs(d)*32)))
        for j in range(25):
            g.move_to(*pts[j]);g.line_to(*pts[j+1]);g.set_line_width(62-44*j/25);g.set_source_rgb(*(col if i%2 else dk));g.stroke()
    g.move_to(-205,150);g.curve_to(-330,-300,330,-300,205,150);g.curve_to(120,215,-120,215,-205,150);g.set_source_rgb(*col);g.fill()
    bl=.12 if (t%2.3)<.12 else 1
    for q in(-1,1):
        g.save();g.translate(q*88,92);g.scale(1,bl);circ(g,0,0,40,CREAM);circ(g,q*-4+6*math.sin(t),4,20,INK);g.restore()
    g.new_sub_path();g.arc(0,132,28,.3,math.pi-.3);g.set_source_rgb(*INK);g.set_line_width(9);g.stroke()
    g.restore()
    beat=1+.14*max(0,math.sin(t*2*math.pi/.6))**3
    blue=cl((t-4.2)/.6);hc=tuple(RED[i]*(1-blue)+hx("2B4BFF")[i]*blue for i in range(3))
    for i,(x,y,z) in enumerate(((-95,-55,44),(95,-55,44),(0,-90,60))):
        p=pop(t,1.3+i*.45)
        if p>0: heart(g,CX+x,y0+y,(z+9)*p*beat,CREAM);heart(g,CX+x,y0+y,z*p*beat,hc)
    if t<4.05: txt(g,"2 für die Kiemen,",CX,1425,68,CREAM,t,2.3);txt(g,"1 für den Körper",CX,1510,68,CREAM,t,2.6)
    else: txt(g,"Und sein Blut",CX,1420,80,CREAM,t,4.1);txt(g,"ist blau!",CX,1520,110,CREAM,t,4.4)
def cleo(g,t):
    g.set_source_rgb(*hx("F2643D"));g.paint();badge(g,3,t,INK,YEL)
    txt(g,"Kleopatra lebte näher",CX,430,80,CREAM,t,.25);txt(g,"an der Mondlandung",CX,530,86,INK,t,.5);txt(g,"als am Bau der Pyramiden",CX,635,72,CREAM,t,.9)
    X=250;ys=(800,1180,1485)
    k=ease(t,1.6,.8)
    def seg(a,b,k,col):
        if k>0: g.move_to(X,a);g.line_to(X,a+(b-a)*k);g.set_line_width(20);g.set_line_cap(1);g.set_source_rgb(*col);g.stroke()
    seg(ys[0],ys[1],ease(t,2.0,.9),INK);seg(ys[1],ys[2],ease(t,3.5,.8),YEL)
    def node(y,a,l1,l2,ic):
        p=pop(t,a)
        if p<=0:return
        circ(g,X,y,84*p,CREAM);g.save();g.translate(X,y);g.scale(p,p);ic();g.restore()
        txt(g,l1,X+120,y-28,54,CREAM,t,a+.1,"l",620);txt(g,l2,X+120,y+34,42,INK,t,a+.15,"l",620)
    def pyr():
        g.move_to(-56,38);g.line_to(-4,-52);g.line_to(18,38);g.close_path();g.set_source_rgb(*YEL);g.fill()
        g.move_to(-4,-52);g.line_to(58,38);g.line_to(18,38);g.close_path();g.set_source_rgb(*hx("D9962B"));g.fill()
    def crown():
        g.move_to(-52,36);g.line_to(-58,-28);g.line_to(-26,2);g.line_to(0,-46);g.line_to(26,2);g.line_to(58,-28);g.line_to(52,36);g.close_path();g.set_source_rgb(*YEL);g.fill()
        for x,y in((-58,-32),(0,-50),(58,-32)):circ(g,x,y,9,RED)
    def moon():
        circ(g,0,0,54,hx("B9B4C9"))
        for x,y,r in((-18,-14,13),(20,8,17),(-10,26,9)):circ(g,x,y,r,hx("948EAA"))
    node(ys[0],1.6,"Cheops-Pyramide","um 2560 v. Chr.",pyr);node(ys[1],2.7,"Kleopatra","69–30 v. Chr.",crown);node(ys[2],4.2,"Mondlandung","1969",moon)
    txt(g,"rund 2.500 Jahre",X+70,990,66,INK,t,2.5,"l",620);txt(g,"nur rund 2.000 Jahre",X+70,1333,66,YEL,t,3.9,"l",620)
def outro(g,t):
    g.set_source_rgb(*INK);g.paint();stars(g,t)
    txt(g,"Welchen kanntest",CX,560,100,CREAM,t,.1);txt(g,"du noch nicht?",CX,680,110,YEL,t,.35)
    for i,col in enumerate((YEL,hx("19B5BD"),hx("F2643D"))):
        p=pop(t,.8+i*.2);y=960+16*math.sin(t*4-i*.8);circ(g,CX-270+i*270,y,112*p,col);txt(g,str(i+1),CX-270+i*270,y,140,INK,t,.8+i*.2)
    txt(g,"Schreib’s in die Kommentare",CX,1230,66,CREAM,t,1.6)
SC=[("hook",hook,2.4),("venus",venus,7.2),("octo",octo,7.2),("cleo",cleo,7.2),("outro",outro,4.8)]
def frame(f,t):
    s=c.ImageSurface(c.FORMAT_RGB24,W,H);g=c.Context(s);f(g,t);return s
if sys.argv[1]=="still":
    sh=c.ImageSurface(c.FORMAT_RGB24,W*5//2,H//2*2);g=c.Context(sh);g.scale(.5,.5)
    for i,(f,t) in enumerate(((hook,1.8),(venus,3),(venus,6.5),(octo,3.6),(octo,6),(cleo,3.3),(cleo,6.5),(outro,3.5))):
        g.set_source_surface(frame(f,t),(i%5)*W,(i//5)*H);g.paint()
    sh.write_to_png("still.png")
else:
    n,f,d=next(x for x in SC if x[0]==sys.argv[1])
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast t_{n}.mp4 && mv t_{n}.mp4 {n}.mp4",shell=True,stdin=-1)
    for i in range(round(d*F)): p.stdin.write(bytes(frame(f,i/F).get_data()))
    p.stdin.close();sys.exit(p.wait())
