"""Draws the data model diagram for /projects/f1-tableau-dashboard.
Run from the repo root (Windows: py; needs Pillow and the Inter font):
    py scripts/diagrams/f1-tableau-dashboard.py site        -> data-model_dark.png
    py scripts/diagrams/f1-tableau-dashboard.py site-light  -> data-model_light.png
Colours are the site tokens from app/globals.css (.dark and :root)."""
import os
from PIL import Image, ImageDraw, ImageFont
S=2; W,H=1200,620
import sys
TH={'football':dict(BG='#16201c',CARD='#1e2b26',BORDER='#34453e',T='#eceee8',B='#a3aba6',D='#748079',A='#f2a93b',LN='#46c6d8'),
    'site-light':dict(BG='#eef2f8',CARD='#ffffff',BORDER='#c5d0e0',T='#0b1220',B='#33425c',D='#556580',A='#0f766e',LN='#7e90ad'),
    'site':dict(BG='#0b1220',CARD='#101a2e',BORDER='#2a3a5c',T='#e6edf7',B='#9db0c8',D='#5b7197',A='#5eead4',LN='#5b7197')}
th=sys.argv[1] if len(sys.argv)>1 else 'site'; globals().update(TH[th])
OUT=os.path.join('public','projects','f1-tableau-dashboard','data-model_'+('light' if th=='site-light' else 'dark')+'.png')
im=Image.new('RGB',(W*S,H*S),BG); d=ImageDraw.Draw(im)
F=os.environ.get('INTER_DIR', '/usr/share/fonts/opentype/inter/')
def f(n,s): return ImageFont.truetype(os.path.join(F,n),int(s*S))
fT=f('Inter-SemiBold.otf',20); fS=f('Inter-Regular.otf',12.5); fH=f('Inter-SemiBold.otf',14.5); fB=f('Inter-Regular.otf',12); fL=f('Inter-Medium.otf',10.5)
def P(*v): return [x*S for x in v]
def card(x,y,w,h,title,lines,hl=False):
    d.rounded_rectangle(P(x,y,x+w,y+h),radius=10*S,fill=CARD,outline=A if hl else BORDER,width=(2 if hl else 1)*S)
    d.text(P(x+16,y+14),title,font=fH,fill=T)
    for i,l in enumerate(lines): d.text(P(x+16,y+38+i*19),l,font=fB,fill=B)
def arrow(x1,y1,x2,y2,col=A,w=2.5,head=True):
    d.line(P(x1,y1,x2,y2),fill=col,width=int(w*S))
    if head:
        import math
        a=math.atan2(y2-y1,x2-x1); L=9
        pts=[(x2,y2),(x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45)),(x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))]
        d.polygon([(px*S,py*S) for px,py in pts],fill=col)
def dashed(pts,col,w=1.6,dash=6):
    import math
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        L=math.hypot(x2-x1,y2-y1); n=int(L//(dash*2))+1
        for i in range(n):
            a=i*2*dash/L; b=min((i*2+1)*dash/L,1)
            d.line(P(x1+(x2-x1)*a,y1+(y2-y1)*a,x1+(x2-x1)*b,y1+(y2-y1)*b),fill=col,width=int(w*S))
def poly(pts,col,w=1.6):
    d.line([(x*S,y*S) for x,y in pts],fill=col,width=int(w*S),joint='curve')
d.rounded_rectangle(P(0,0,W,H),radius=16*S,fill=BG)
d.text(P(46,34),'Formula 1 Season & Race: from open CSVs to two Tableau pages',font=fT,fill=T)
d.text(P(46,66),'Tableau Public. Data: TracingInsights RaceData (CC0) and the OpenF1 API, seasons 2023 to 2025, 70 races.',font=fS,fill=B)
card(46,140,220,170,'TracingInsights RaceData',['CSVs: results, lap times,','pit stops, standings,','qualifying, safety car','periods'])
card(46,380,220,110,'OpenF1 API',['tyre stints saved to CSV','3,977 stints, all 70 races'])
X0,Y0,X1,Y1=316,104,870,540
d.rounded_rectangle(P(X0,Y0,X1,Y1),radius=12*S,outline=BORDER,width=S)
d.text(P(X0+16,Y0+12),'THREE TABLEAU DATA SOURCES · YEAR FILTER 2023 TO 2025 · EXTRACTS',font=fL,fill=D)
cx,cw=336,514
card(cx,136,cw,96,'F1 Season  (relationships)',['driver_standings as the base, one row per driver per round,','related to races, drivers, results (race + driver), constructors'])
card(cx,246,cw,76,'F1 Constructors  (relationships)',['constructor_standings, related to races and constructors'])
card(cx,336,cw,186,'F1 Race  (physical joins, then a relationship)',['lap_times inner join races on race id','range joins: safety_cars, virtual_safety_cars','     race matches and lap between Deployed and Retreated','left joins: pit_stops, results, drivers, constructors, qualifying','relationship: OpenF1 tyre stints on race id + car number','check: 2025 São Paulo = 1,249 lap rows, no duplicates'])
for y in (184,284,410): arrow(270,225,cx-4,y)
dashed([(270,435),(cx-4,470)],A); 
import math
arrow(cx-14,468,cx-4,470,col=A)
d.text(P(272,486),'relationship',font=fL,fill=D)
card(916,150,238,140,'Season page',['race winners strip','championship by round','points gap, podiums','constructors share'],hl=True)
card(916,382,238,140,'Race page',['position every lap, SC band','tyre strategy','grid to finish','lap time vs field median'],hl=True)
arrow(cx+cw+4,184,912,205); arrow(cx+cw+4,284,912,250); arrow(cx+cw+4,430,912,452)
dashed([(1035,292),(1035,372)],A); arrow(1035,366,1035,378)
d.text(P(1045,318),'parameter action',font=fL,fill=D); d.text(P(1045,332),'click a winner',font=fL,fill=D); d.text(P(1045,346),'to open the race',font=fL,fill=D)
d.text(P(46,566),'LODs: 20 FIXED expressions, each keyed on year or race id. Table calcs: WINDOW_MAX, LOOKUP, TOTAL. Range joins because relationships only match on equality.',font=fB,fill=B)
d.text(P(46,586),'Actions: highlight, filter, parameter and set, each with a job. A Year parameter switches the Season page between 2023, 2024 and 2025.',font=fB,fill=B)
im.save(OUT, optimize=True)  # saved at 2x (2400 px wide)
