"""Draws the data model diagram for /projects/football-tableau-dashboard.
Run from the repo root (Windows: py; needs Pillow and the Inter font):
    py scripts/diagrams/football-tableau-dashboard.py site        -> data-model_dark.png
    py scripts/diagrams/football-tableau-dashboard.py site-light  -> data-model_light.png
Colours are the site tokens from app/globals.css (.dark and :root)."""
import os
from PIL import Image, ImageDraw, ImageFont
S=2; W,H=1200,620
import sys
TH={'football':dict(BG='#16201c',CARD='#1e2b26',BORDER='#34453e',T='#eceee8',B='#a3aba6',D='#748079',A='#f2a93b',LN='#46c6d8'),
    'site-light':dict(BG='#eef2f8',CARD='#ffffff',BORDER='#c5d0e0',T='#0b1220',B='#33425c',D='#556580',A='#0f766e',LN='#7e90ad'),
    'site':dict(BG='#0b1220',CARD='#101a2e',BORDER='#2a3a5c',T='#e6edf7',B='#9db0c8',D='#5b7197',A='#5eead4',LN='#5b7197')}
th=sys.argv[1] if len(sys.argv)>1 else 'site'; globals().update(TH[th])
OUT=os.path.join('public','projects','football-tableau-dashboard','data-model_'+('light' if th=='site-light' else 'dark')+'.png')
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
d.text(P(46,34),'Euro & Copa América 2024: from open event data to two Tableau pages',font=fT,fill=T)
d.text(P(46,66),'Tableau Public. Data: StatsBomb open data (Euro 2024 and Copa América 2024, 83 matches).',font=fS,fill=B)
# pipeline
card(46,180,180,130,'StatsBomb JSON',['matches, lineups, events','83 matches','~3,500 events per match'])
arrow(230,245,262,245)
card(266,180,190,130,'flatten_statsbomb.py',['Python, standard library','6 CSVs + pizza scaffold','shootout shots flagged'])
arrow(460,245,492,245)
# data source container
X0,Y0,X1,Y1=496,104,940,540
d.rounded_rectangle(P(X0,Y0,X1,Y1),radius=12*S,outline=BORDER,width=S)
d.text(P(X0+16,Y0+12),'TABLEAU DATA SOURCE · RELATIONSHIPS',font=fL,fill=D)
mx,my,mw,mh=516,236,150,96
card(mx,my,mw,mh,'matches',['one row per match','83 rows'])
rx,rw,rh=754,170,52
right=[('shots','shot · 2,130 rows'),('goals','goal · 187 incl. 11 own'),('team_momentum','team × 5 min · 3,060'),('player_match_stats','player × match · 2,599')]
ys=[138,200,262,324]
for (t,s),y in zip(right,ys):
    d.rounded_rectangle(P(rx,y,rx+rw,y+rh),radius=8*S,fill=CARD,outline=BORDER,width=S)
    d.text(P(rx+12,y+9),t,font=fH,fill=T); d.text(P(rx+12,y+30),s,font=fB,fill=B)
    cy=y+rh/2; poly([(mx+mw,my+mh/2),(722,my+mh/2),(722,cy),(rx,cy)],LN)
d.text(P(mx+16,my+mh+8),'match_id, one to many →',font=fL,fill=D)
# lineups and pizza
ly=430
d.rounded_rectangle(P(rx,ly,rx+rw,ly+rh),radius=8*S,fill=CARD,outline=BORDER,width=S)
d.text(P(rx+12,ly+9),'lineups',font=fH,fill=T); d.text(P(rx+12,ly+30),'player × match · 4,205',font=fB,fill=B)
poly([(rx+rw/2,ys[3]+rh),(rx+rw/2,ly)],LN)
d.text(P(rx+rw/2-8,ys[3]+rh+10),'one to one',font=fL,fill=D,anchor='ra')
d.text(P(rx+rw/2-8,ys[3]+rh+24),'match + player',font=fL,fill=D,anchor='ra')
d.rounded_rectangle(P(mx,ly,mx+mw+30,ly+rh),radius=8*S,fill=CARD,outline=BORDER,width=S)
d.text(P(mx+12,ly+9),'pizza_scaffold',font=fH,fill=T); d.text(P(mx+12,ly+30),'12 slices × 24 points',font=fB,fill=B)
dashed([(mx+mw+30,ly+rh/2),(738,ly+rh/2),(738,ys[3]+rh/2+8),(rx,ys[3]+rh/2+8)],LN)
d.text(P(mx+16,ly+rh+8),'related by a 1 = 1 calculation',font=fL,fill=D)
d.text(P(X0+16,Y1-28),'Filter: is_shootout = False (63 shootout shots out, 194.6 xG left)',font=fB,fill=B)
# pages
arrow(944,215,976,215); arrow(944,405,976,405)
card(980,140,184,150,'MATCH page',['shot map, momentum','xG race, head to head','best chances','match picker (this page)'],hl=True)
card(980,330,184,150,'PLAYER page',['percentile pizza','hex shot zones, finishing','form, match log','p.Player parameter'],hl=True)
d.text(P(46,566),'LODs: FIXED for team averages and position groups, INCLUDE for per-match player averages. Table calcs: RUNNING_SUM, RANK_UNIQUE, RANK_PERCENTILE.',font=fB,fill=B)
d.text(P(46,586),'Actions: hover highlight on MATCH, parameter action on the finishing scatter, navigation buttons between pages.',font=fB,fill=B)
im.save(OUT, optimize=True)  # saved at 2x (2400 px wide)
