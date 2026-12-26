"""Чертежи для теории: примитивы, из которых собирают SVG. Ось y направлена вниз."""
import math

BLUE = "#2f5d8a"  # выделенные линии: высота, биссектриса, параллельная прямая


def mix(a, b, k):
    """Точка на отрезке ab: a при k = 0, b при k = 1."""
    return a[0] + k * (b[0] - a[0]), a[1] + k * (b[1] - a[1])


class Picture:
    def __init__(s, out, w, h):
        s.out, s.w, s.h, s.b = out, w, h, []
    # ломаная через точки
    def line(s,*p,c='#1c1c1c',w=1.6,d=''):
        s.b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"'+(f' stroke-dasharray="{d}"' if d else '')+'/>')
    # подпись: i — курсив, z — размер, sub — нижний индекс
    def t(s,x,y,v,i=True,z=17,sub=''):
        sb=f'<tspan font-size="11" dy="4">{sub}</tspan>' if sub else ''
        s.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" text-anchor="middle"'+(' font-style="italic"' if i else '')+f'>{v}{sb}</text>')
    # прямой угол в точке p между направлениями u и v
    def right(s,p,u,v,k=10):
        n=lambda a:(a[0]/math.hypot(*a),a[1]/math.hypot(*a)); u,v=n(u),n(v)
        s.line((p[0]+k*u[0],p[1]+k*u[1]),(p[0]+k*(u[0]+v[0]),p[1]+k*(u[1]+v[1])),(p[0]+k*v[0],p[1]+k*v[1]),w=1)
    # чёрточки равных отрезков
    def tick(s,a,b,n=1):
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; L=math.hypot(b[0]-a[0],b[1]-a[1]); ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
        for k in range(n):
            o=(k-(n-1)/2)*5; x,y=mx+o*ux,my+o*uy
            s.line((x-5*uy,y+5*ux),(x+5*uy,y-5*ux),w=1.2)
    # дуга угла с вершиной p между лучами pa и pb
    def arc(s,p,a,b,r=20):
        q=lambda v:(p[0]+r*(v[0]-p[0])/math.dist(p,v),p[1]+r*(v[1]-p[1])/math.dist(p,v)); a,b=q(a),q(b)
        sw=1 if (a[0]-p[0])*(b[1]-p[1])-(a[1]-p[1])*(b[0]-p[0])>0 else 0
        s.b.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} A{r},{r} 0 0 {sw} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="#2f5d8a" stroke-width="1.2"/>')
    # записать <имя>.svg
    def save(s,n,title):
        open(f'{s.out}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" font-family="Times New Roman, Times, serif" fill="#1c1c1c">\n<title>{title}</title>\n'+'\n'.join(s.b)+'\n</svg>\n')
