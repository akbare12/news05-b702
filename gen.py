from PIL import Image, ImageDraw, ImageFont
import textwrap, math, random
W=H=1024
img=Image.new('RGB',(W,H),(244,236,216)); d=ImageDraw.Draw(img)
SER='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SAN='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def F(p,s): return ImageFont.truetype(p,s)
def wrap(t,f,w):
    words=t.split(); lines=[]; cur=''
    for x in words:
        s=(cur+' '+x).strip()
        if d.textlength(s,font=f)<=w: cur=s
        else: lines.append(cur); cur=x
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,fill=(20,20,20),w=900,lh=None,maxl=9):
    lh=lh or int(f.size*1.18)
    for i,ln in enumerate(wrap(t,f,w)[:maxl]):
        d.text((x,y+i*lh),ln,font=f,fill=fill)
    return y+min(len(wrap(t,f,w)),maxl)*lh
def pill(x,y,label,color):
    f=F(SAN,10); tw=d.textlength(label,font=f)+14
    d.rounded_rectangle([x,y,x+tw,y+15],7,fill=color)
    d.text((x+7,y+2),label,font=f,fill=(255,255,255)); return x+tw
COL={'CONFIRMED':(24,122,64),'REPORTED':(184,110,16),'CLAIM':(168,38,44),'SCHEDULED':(64,72,160)}
def scene(x,y,w,h,kind,c1,c2):
    for i in range(h):
        t=i/max(h-1,1); c=tuple(int(c1[j]*(1-t)+c2[j]*t) for j in range(3))
        d.line([x,y+i,x+w,y+i],fill=c)
    d.ellipse([x+w-52,y+10,x+w-22,y+40],fill=(250,214,110))
    rnd=random.Random(kind)
    if kind%5==0:  # skyline
        for i in range(7):
            bw=w//8; bh=24+rnd.randint(0,h//2)
            d.rectangle([x+6+i*bw,y+h-bh,x+2+(i+1)*bw,y+h],fill=(28,34,52))
            for wy in range(y+h-bh+6,y+h-6,12):
                d.rectangle([x+10+i*bw,wy,x+16+i*bw,wy+5],fill=(255,220,130))
    elif kind%5==1:  # mountains / road
        d.polygon([(x,y+h),(x+w*0.35,y+18),(x+w*0.62,y+h)],fill=(52,74,66))
        d.polygon([(x+w*0.4,y+h),(x+w*0.72,y+26),(x+w,y+h)],fill=(34,54,60))
        d.polygon([(x+w*0.44,y+h),(x+w*0.56,y+h),(x+w*0.52,y+h-34),(x+w*0.48,y+h-34)],fill=(240,235,210))
    elif kind%5==2:  # waves + vessel
        for r in range(4):
            yy=y+h-14-r*13
            pts=[(x+i*8,yy+5*math.sin(i/3+r)) for i in range(w//8+1)]
            d.line(pts,fill=(220,240,250),width=3)
        d.polygon([(x+w*0.3,y+h-42),(x+w*0.72,y+h-42),(x+w*0.64,y+h-24),(x+w*0.38,y+h-24)],fill=(24,30,44))
        d.rectangle([x+w*0.46,y+h-62,x+w*0.58,y+h-42],fill=(200,60,50))
    elif kind%5==3:  # jet / arcs
        for r in range(3):
            d.arc([x+20+r*22,y+8+r*10,x+w-20-r*10,y+h+30],200,340,fill=(255,255,255),width=3)
        cx,cy=x+w*0.55,y+h*0.45
        d.polygon([(cx-58,cy+12),(cx+52,cy-16),(cx+62,cy-6),(cx-30,cy+20)],fill=(245,245,240))
        d.polygon([(cx-8,cy+2),(cx+16,cy-26),(cx+28,cy-24),(cx+12,cy+8)],fill=(190,44,44))
    else:  # ballot / crowd dots
        d.rounded_rectangle([x+w*0.34,y+h*0.34,x+w*0.68,y+h-8],6,fill=(250,248,240))
        d.rectangle([x+w*0.42,y+h*0.42,x+w*0.60,y+h*0.52],fill=(30,30,30))
        d.ellipse([x+w*0.47,y+12,x+w*0.55,y+12+h*0.22],fill=(220,70,60))
        for i in range(9):
            cx=x+18+i*(w-36)/8; cy=y+h-16-(i%3)*7
            d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=(30,36,54))
# masthead
d.rectangle([0,0,W,118],fill=(250,243,214))
d.rectangle([0,112,W,118],fill=(10,42,52))
d.text((22,12),'THE WORLD IN ONE PAGE  •  30 STORIES  •  13 PICTURED',font=F(SAN,15),fill=(150,30,36))
d.text((20,34),'Saturday 5 December 2026',font=F(SER,46),fill=(10,42,52))
d.text((760,40),'NEWS',font=F(SER,34),fill=(150,30,36))
d.text((760,78),'EDITION',font=F(SAN,16),fill=(10,42,52))
# ticker
d.rectangle([0,118,W,143],fill=(178,32,38))
d.text((14,123),'KYIV BARRAGE  •  GAMBIA VOTES  •  F-16 DOWN NEAR HORMUZ  •  FORT HOOD 1PM CST  •  BITCOIN BELOW $50K',font=F(SAN,14),fill=(255,255,255))
# KPI strip
kpis=[('1.15M','Gambia voters'),('4','killed Kyiv/Kaniv'),('123','drones overnight'),('26','Fujian tunnel dead'),('5 + ~30','Reko Diq toll'),('1961','last US execution'),('3rd','night over Riyadh')]
x=10
for i,(n,l) in enumerate(kpis):
    w=138 if i<6 else 146
    d.rounded_rectangle([x,150,x+w,198],7,fill=(18,48,58),outline=(18,48,58),width=2)
    d.text((x+8,153),n,font=F(SER,21),fill=(250,214,110))
    text(x+8,178,l,F(SAN,10),(245,245,240),w=w-14,lh=11,maxl=2)
    x+=w+6
heroes=[
 (1,'UKRAINE · WAR','Russian barrage hits Kyiv and Kaniv overnight','123 drones, 25 cruise missiles; 4 killed.','WHY: strike scale drives power cuts.','CONFIRMED','Wire reports',0,(70,90,140),(210,150,90)),
 (2,'GAMBIA · ELECTION','Gambia votes as Barrow seeks a third term','1.15M voters; 7 candidates.','WHY: third-term test for democracy.','CONFIRMED','Wire reports',4,(240,190,90),(120,170,110)),
 (3,'HORMUZ · MILITARY','US F-16 down off Oman; pilot rescued','Ejected pilot rescued by drone boat.','WHY: cause disputed, tensions rise.','CLAIM','US / Iran claims',3,(90,160,200),(240,200,140)),
]
x=10
for num,kick,head,sub,why,status,src,kind,c1,c2 in heroes:
    w=331
    d.rounded_rectangle([x,206,x+w,428],9,fill=(255,253,246),outline=(120,105,75),width=2)
    scene(x+6,212,w-12,84,kind,c1,c2)
    d.ellipse([x+12,218,x+50,256],fill=(178,32,38))
    d.text((x+24,226),str(num),font=F(SAN,20),fill=(255,255,255))
    d.text((x+12,302),kick,font=F(SAN,11),fill=(150,30,36))
    y=text(x+12,318,head,F(SER,19),w=w-24,lh=22,maxl=2)
    y=text(x+12,y+1,sub,F(REG,13),w=w-24,lh=16,maxl=2)
    y=text(x+12,y+1,why,F(SAN,11),(70,70,70),w=w-24,lh=14,maxl=2)
    pill(x+12,404,status,COL[status]); d.text((x+130,407),src,font=F(REG,11),fill=(90,90,90))
    x+=w+6
small=[
 (4,'USA · JUSTICE','Fort Hood: Hasan firing squad set 1pm CST','First since 1961','SCHEDULED',0),
 (5,'SAUDI · DEFENCE','Houthi missile downed over Riyadh, 3rd night','','REPORTED',3),
 (6,'CHINA · DISASTER','Fujian tunnel truck fire kills 26','','CONFIRMED',1),
 (7,'PAKISTAN · ATTACK','Reko Diq mine attack: 5 killed, hostages taken','~24-30 hostages','REPORTED',1),
 (8,'MARKETS · CRYPTO','Bitcoin below $50k amid encryption fears','~$41-45k intraday','REPORTED',4),
 (9,'UKRAINE · ENERGY','All-day power cuts after grid strikes','','CONFIRMED',0),
 (10,'QATAR · DIPLOMACY','Doha Forum opens; Iran/US stalemate','Araghchi attends','REPORTED',4),
 (11,'UAE · SHIPPING','Tankers hit, fire off Fujairah near Hormuz','','REPORTED',2),
 (12,'RUSSIA · INCIDENT','Sarov explosion kills 5; radiation normal','','REPORTED',0),
 (13,'SAUDI · REPORTED','Farasan pier hit, limited damage reported','','REPORTED',2),
]
d.rectangle([0,430,W,648],fill=(30,34,54))
pal=[((80,110,170),(230,170,100)),((240,180,80),(140,180,120)),((100,170,200),(250,220,150)),((170,90,90),(240,200,150))]
for i,(num,kick,head,sub,status,kind) in enumerate(small):
    col=i%5; row=i//5; x=10+col*202; y=436+row*104; w=196; h=98
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=(255,253,246),outline=(140,125,95),width=1)
    c1,c2=pal[i%4]; scene(x+5,y+5,w-10,30,kind+i,c1,c2)
    d.ellipse([x+8,y+8,x+34,y+34],fill=(10,42,52))
    d.text((x+15 if num<10 else x+11,y+12),str(num),font=F(SAN,13),fill=(255,255,255))
    d.text((x+9,y+39),kick,font=F(SAN,9),fill=(150,30,36))
    yy=text(x+9,y+51,head,F(SAN,12),w=w-18,lh=14,maxl=2)
    if sub: d.text((x+9,yy),sub,font=F(REG,10),fill=(80,80,80))
    pill(x+w-86,y+h-20,status,COL[status])
# map panel bottom-left
mx,my,mw,mh=516,650,498,322
d.rounded_rectangle([mx,my,mx+mw,my+mh],9,fill=(186,222,204))
d.text((mx+14,my+10),'WORLD MAP — PINS MATCH STORY NUMBERS',font=F(SAN,13),fill=(10,42,52))
# stylised continents as dot clusters
continents=[(60,90,120,70),(105,185,70,95),(235,70,95,60),(250,140,85,110),(345,75,120,80),(390,205,75,55)]
rnd=random.Random(702)
for cx,cy,cw,ch in continents:
    for _ in range(260):
        px=mx+cx+rnd.gauss(0,cw/3.4); py=my+cy+rnd.gauss(0,ch/3.4)
        if mx+8<px<mx+mw-8 and my+36<py<my+mh-26:
            d.ellipse([px,py,px+4,py+4],fill=(24,96,72))
pins=[(1,295,88),(2,222,175),(3,368,118),(4,92,112),(5,332,142),(6,425,120),(7,392,100),(10,338,168),(11,380,148),(12,322,72)]
for n,px,py in pins:
    d.ellipse([mx+px-10,my+py-10,mx+px+10,my+py+10],fill=(220,50,50),outline=(255,255,255),width=2)
    d.text((mx+px-(4 if n<10 else 7),my+py-7),str(n),font=F(SAN,11),fill=(255,255,255))
d.text((mx+14,my+mh-24),'Pins: Kyiv 1 · Gambia 2 · Hormuz 3/11 · Texas 4 · Riyadh 5 · Fujian 6 · Reko Diq 7',font=F(REG,11),fill=(10,42,52))
# ALSO panel bottom-left, dark
ax,ay,aw,ah=10,650,498,322
d.rounded_rectangle([ax,ay,ax+aw,ay+ah],9,fill=(26,26,38),outline=(26,26,38),width=2)
d.rectangle([ax,ay,ax+aw,ay+34],fill=(178,32,38))
d.text((ax+14,ay+8),'ALSO TODAY — 14 TO 30',font=F(SAN,15),fill=(255,255,255))
also=[
 (14,'Gambia votes by marbles','CONFIRMED'),(15,'Seven candidates face Barrow','CONFIRMED'),
 (16,'Kaniv dam hit, officials claim','CLAIM'),(17,'Kaniv traffic closed after strike','CLAIM'),
 (18,'Reko Diq: 950+ people secured','REPORTED'),(19,'Foreigners among Reko Diq hostages','REPORTED'),
 (20,'Bitcoin traded ~$41-45k intraday','REPORTED'),(21,'Quantum/AI encryption fears cited','REPORTED'),
 (22,'Waltz named White House press secretary','REPORTED'),(23,'Hezbollah Qassem protest campaign','REPORTED'),
 (24,'China-linked hackers claim Artex breach','CLAIM'),(25,'China denies Artex hacking claim','CLAIM'),
 (26,'Iran claims friendly fire in F-16 loss','CLAIM'),(27,'US believes SAM downed the F-16','CLAIM'),
 (28,'Sarov radiation levels normal','REPORTED'),(29,'Araghchi at Doha amid stalemate','REPORTED'),
 (30,'Hasan killed 13 at Fort Hood in 2009','CONFIRMED'),
]
y=ay+42
for n,t,st in also:
    d.ellipse([ax+12,y,ax+36,y+15],fill=(250,214,110))
    d.text((ax+16,y+1),str(n),font=F(SAN,10),fill=(20,20,20))
    d.text((ax+44,y+1),t,font=F(SAN,12),fill=(248,246,238))
    pill(ax+aw-92,y-1,st,COL[st])
    y+=16
# footer date check
d.rectangle([0,980,W,1024],fill=(250,243,214))
d.text((14,984),'DATE CHECK: Bolton 6 months, US jobs -6,000 and Tunisia 23 dead are 4 Dec finals — left out of leads.',font=F(SAN,13),fill=(120,24,30))
d.text((14,1004),'Hormuz cause and Kaniv dam are CLAIM. Labels: CONFIRMED / REPORTED / CLAIM / SCHEDULED. Sources: wire + forum reports.',font=F(REG,12),fill=(10,42,52))
img.save('entry.png')
print('saved entry.png',img.size)
# Family B: 30 stories, 13 pictured, map bottom-left, ALSO light right.
