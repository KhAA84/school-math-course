"""Независимый пересчёт ответов темы 04: треугольники строятся в координатах."""
from sympy import Point, Rational as R, Segment, Triangle, acos, cos, deg, pi, simplify, sin, sqrt


def sas(b, c, angle):
    """Вершины A, B, C по сторонам AC = b, AB = c и углу A."""
    return Point(0, 0), Point(c, 0), Point(b * cos(angle), b * sin(angle))


def sss(a, b, c):
    """Вершины A, B, C по длинам сторон BC = a, AC = b, AB = c."""
    x = R(b**2 + c**2 - a**2, 2 * c)
    return Point(0, 0), Point(c, 0), Point(x, sqrt(b**2 - x**2))


def area(p, q, r):
    return abs(simplify(Triangle(p, q, r).area))


def on(p, q, k):
    """Точка X отрезка PQ, для которой PX = k * PQ."""
    return p + (q - p) * k


def angle(p, v, q):
    a, b = p - v, q - v
    return deg(acos(simplify(a.dot(b) / (a.distance(Point(0, 0)) * b.distance(Point(0, 0))))))


def eq(x, y):
    return simplify(x - y) == 0


ok = {}
ok[1] = (180 - 48 - 67, 48 + 67) == (65, 115)
ok[2] = 180 - 2 * (180 - 124) == 68

A, B, C = Point(7, 0), Point(0, 24), Point(0, 0)
ok[3] = A.distance(B) == 25 and C.distance(A.midpoint(B)) == R(25, 2)
ok[4] = 20 * R(35, 100) == 7

A, B, C = Point(0, 0), Point(10, 0), Point(4, sqrt(209))  # AC = 15
M, N = on(B, A, R(6, 10)), on(B, C, R(6, 10))
ok[5] = eq(A.distance(C), 15) and eq(M.distance(N), 9) and B.distance(M) == 6
ok[6] = eq(area(*sas(8, 15, pi / 6)), 30)
ok[7] = not 5 + 7 > 12 and 4 + 6 > 9 and 9**2 > 4**2 + 6**2

AB = 12 / R(6, 10)
ok[8] = sqrt(AB**2 - 144) == 16
C, A, B = Point(0, 6), Point(-4, 0), Point(9, 0)
ok[9] = (A - C).dot(B - C) == 0

A, B, C = Point(0, 0), Point(12, 0), Point(5, 14)
ok[10] = area(A, B, C) == 84 and 84 - area(A.midpoint(C), B.midpoint(C), C) == 63

A, B, C = sss(15, 20, 10)
D = on(A, C, R(8, 20))
ok[11] = eq(angle(A, B, D), angle(D, B, C)) or abs((angle(A, B, D) - angle(D, B, C)).evalf(30)) < 1e-20
A, B, C = sas(5, 8, pi / 3)
ok[12] = eq(B.distance(C), 7)
A, B, C = Point(0, 0), Point(5 + 5 * sqrt(3), 0), Point(5, 5)
ok[13] = (
    eq(A.distance(C), 5 * sqrt(2)) and eq(B.distance(C), 10) and angle(B, A, C) == 45 and eq(angle(A, B, C), 30)
)
A, B, C = sss(25, 25, 30)
ok[14] = eq(2 * area(A, B, C) / 25, 24)
ok[15] = all(180 - R(a, 2) - R(110 - a, 2) == 125 for a in (20, 50, 90))
O = Point(0, 0)
A, B = Point(-6, 0), Point(0, -8)
M, N = Point(3, 0), Point(0, 4)  # AM = 9, BN = 12, O делит их 2:1
C = M * 2 - B
ok[16] = C == N * 2 - A and A.distance(M) == 9 and B.distance(N) == 12 and A.distance(B) == 10

A, B, C = sss(11, 12, 7)
ok[17] = eq(B.distance(A.midpoint(C)), 7)

# остроугольный треугольник с углом B = 60 и AC = 14: AB = 10, BC = 16
B, A, C = sas(16, 10, pi / 3)
A1, C1 = Segment(B, C).projection(A), Segment(A, B).projection(C)
ok[18] = eq(A.distance(C), 14) and eq(A1.distance(C1), 7) and eq(B.distance(A1) / B.distance(A), B.distance(C1) / B.distance(C))

A, B, C = Point(0, 0), Point(18, 0), Point(4, 10)
K, M = on(A, B, R(1, 3)), on(B, C, R(3, 5))
P = Segment(A, M).intersection(Segment(C, K))[0]
ok[19] = area(A, B, C) == 90 and eq(A.distance(P) / P.distance(M), R(5, 4)) and area(A, P, C) == 20

A, B, C = sas(12, 6, 2 * pi / 3)
L = on(B, C, R(1, 3))
ok[20] = eq(angle(B, A, L), 60) and eq(1 / A.distance(L), R(1, 6) + R(1, 12)) and eq(B.distance(L), 2 * sqrt(7))

bad = [k for k, v in ok.items() if not v]
assert len(ok) == 20 and not bad, f"не сошлись: {bad}"
print(f"тема 04: сошлись все {len(ok)}")
