"""Чертежи темы 04: python3 solutions/04-treugolniki/drawings.py"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from svg import BLUE as B, Picture as P, mix  # noqa: E402

OUT = ROOT / "topics" / "04-treugolniki"

# прямоугольный треугольник с высотой: катеты 3:4
p=P(OUT,320,175); a,b=(25,150),(295,150); h=mix(a,b,.64); c=(h[0],150-270*.48)
p.line(a,b,c,a); p.line(c,h,c=B); p.right(h,(-1,0),(0,-1)); p.right(c,(a[0]-c[0],a[1]-c[1]),(b[0]-c[0],b[1]-c[1]))
p.t(14,157,'A',0);p.t(307,157,'B',0);p.t(c[0],c[1]-6,'C',0);p.t(h[0],168,'H',0)
m=mix(a,c,.5);p.t(m[0]-10,m[1]-5,'b');m=mix(b,c,.5);p.t(m[0]+11,m[1]-5,'a');p.t(h[0]-10,100,'h');p.t((a[0]+h[0])/2,167,'b',sub='c');p.t((b[0]+h[0])/2,167,'a',sub='c')
p.save('right-triangle','Прямоугольный треугольник с высотой к гипотенузе')
# подобие
p=P(OUT,300,190); a,b,c=(25,165),(110,20),(275,165); m,n=mix(b,a,.6),mix(b,c,.6)
p.line(a,b,c,a);p.line(m,n,c=B);p.t(13,172,'A',0);p.t(110,14,'B',0);p.t(288,172,'C',0);p.t(m[0]-12,m[1]+3,'M',0);p.t(n[0]+13,n[1]+1,'N',0)
p.arc(a,b,c);p.arc(m,b,n);p.save('parallel-line','Прямая MN параллельна стороне AC')
# медиана, биссектриса, высота
p=P(OUT,620,185)
for k,(ttl) in enumerate(['медиана','биссектриса','высота']):
    o=205*k; a,b,c=(o+18,135),(o+70,22),(o+192,135)
    p.line(a,b,c,a);p.t(a[0]-9,150,'A',0);p.t(b[0],15,'B',0);p.t(c[0]+7,150,'C',0);p.t((a[0]+c[0])/2,178,ttl,0,16)
    if k==0: d=mix(a,c,.5);p.tick(a,d);p.tick(d,c);l='M'
    if k==1: q=math.dist(a,b)/(math.dist(a,b)+math.dist(b,c));d=mix(a,c,q);p.arc(b,a,d,22);p.arc(b,d,c,27);l='D'
    if k==2: d=(b[0],135);p.right(d,(1,0),(0,-1));l='H'
    p.line(b,d,c=B,w=2);p.t(d[0],152,l,0)
p.save('median-bisector-altitude','Медиана, биссектриса и высота из вершины B')
# обозначения
p=P(OUT,300,175); a,b,c=(25,145),(275,145),(105,22)
p.line(a,b,c,a);p.arc(a,c,b,24);p.arc(b,c,a,30);p.arc(c,a,b,20)
p.t(13,152,'A',0);p.t(288,152,'B',0);p.t(105,15,'C',0);p.t(150,163,'c');p.t(200,78,'a');p.t(52,82,'b');p.t(60,132,'α');p.t(229,136,'β');p.t(110,61,'γ')
p.save('notation','Стороны a, b, c лежат против углов α, β, γ')
