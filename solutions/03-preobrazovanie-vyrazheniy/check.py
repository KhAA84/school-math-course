"""Независимый пересчёт ответов темы 03."""
from sympy import Rational as R, cancel, expand, factor, simplify, solve, sqrt, symbols

a, b, x, y = symbols("a b x y")


def same(p, q):
    return simplify(p - q) == 0


p, q = solve(x**2 - 5 * x + 3, x)  # числа из задания 18
quad = x**2 - 6 * x + y**2 + 4 * y + 20

checks = {
    "1": same((3 * x - 2 * y) ** 2, 9 * x**2 - 12 * x * y + 4 * y**2)
    and same((2 * a + 5) * (5 - 2 * a), 25 - 4 * a**2)
    and same((x + 2) ** 3, x**3 + 6 * x**2 + 12 * x + 8),
    "2": (103**2 - 97**2, 51 * 49) == (1200, 2499),
    "3": same((7 * a - 4 * b) * (7 * a + 4 * b), 49 * a**2 - 16 * b**2)
    and same((2 * x + 3) * (4 * x**2 - 6 * x + 9), 8 * x**3 + 27)
    and same((2 * x - 5) ** 2, 4 * x**2 - 20 * x + 25),
    "4": same(3 * a * b * (2 * a - 3 * b), 6 * a**2 * b - 9 * a * b**2)
    and same((x - 3) * (x**2 + 2), x**3 - 3 * x**2 + 2 * x - 6),
    "5": same((x - 3) * (x - 4), x**2 - 7 * x + 12)
    and same((2 * x - 1) * (x + 3), 2 * x**2 + 5 * x - 3),
    "6": same((x**2 - 9) / (x**2 - 6 * x + 9), (x + 3) / (x - 3)),
    "7": same(3 / (x - 2) - 12 / (x**2 - 4), 3 / (x + 2)),
    "8": ((9 * a**2 - 16) / (3 * a - 4) - 3 * a).subs(a, R(27, 10)) == 4,
    "9": cancel(((2 * x + 3 * y) ** 2 - (2 * x - 3 * y) ** 2) / (x * y)) == 24,
    "10": ((a**3 - 27) / (a**2 + 3 * a + 9)).subs(a, R(21, 2)) == R(15, 2),
    "11": all(simplify(r**2 + 1 / r**2) == 23 for r in solve(x + 1 / x - 5, x)),
    "12": ((3 * a - 2 * b) / (a + b)).subs({a: 4, b: 1}) == 2,
    "13": ((1 / (a - 1) - 1 / (a + 1)) * (a**2 - 1)).subs(a, R(73, 10)) == 2,
    "14": 2027**2 - 2026 * 2028 == 1,
    "15": simplify((sqrt(11) + sqrt(3)) ** 2 - 2 * sqrt(33)) == 14,
    "16": same(factor(x**4 + 4), (x**2 + 2 * x + 2) * (x**2 - 2 * x + 2)),
    "17": quad.subs({x: 3, y: -2}) == 7 and same(quad, (x - 3) ** 2 + (y + 2) ** 2 + 7),
    "18": (expand(p**3 + q**3), expand(p**4 + q**4)) == (80, 343),
    "19": same(((a + b) / (a - b) - (a - b) / (a + b)) / (2 * a / (a - b)), 2 * b / (a + b)),
    "20": all((n**3 - n) % 24 == 0 for n in range(1, 2000, 2)),
}
bad = [k for k, ok in checks.items() if not ok]
assert not bad, f"не сошлись: {bad}"
print(f"тема 03: сошлись все {len(checks)}")
