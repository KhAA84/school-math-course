"""Независимый пересчёт ответов темы 02."""
from sympy import Rational as R, sqrt, root, real_root, simplify, symbols, N, Abs

a = symbols("a", positive=True)

checks = {
    "1": (R(2) ** -3, R(2, 5) ** -2, (-3) ** 4, -(3**4), 7**0) == (R(1, 8), R(25, 4), 81, -81, 1),
    "2": R(3) ** 7 * R(3) ** -4 / 3**2 == 3,
    "3": (R("0.00047"), 62500000) == (R("4.7") * R(10) ** -4, R("6.25") * 10**7),
    "4": (sqrt(R("0.49") * 121), simplify(sqrt(72) / sqrt(2)), sqrt(25 * 16)) == (R("7.7"), 6, 20),
    "5": sqrt(75) + 2 * sqrt(12) - sqrt(27) == 6 * sqrt(3),
    "6": (real_root(-64, 3), root(81, 4), root(R(1, 32), 5)) == (-4, 3, R(1, 2)),
    "7": (R(27) ** R(2, 3), R(16) ** R(-3, 4), R(1, 4) ** R(-1, 2)) == (9, R(1, 8), 2),
    "8": simplify(R(5) ** R(36, 100) * R(25) ** R(32, 100)) == 5,
    "9": simplify((R(2) ** R(3, 5) * R(5) ** R(2, 3)) ** 15 / 10**9) == 5,
    "10": simplify(R(4) ** R(1, 5) * R(16) ** R(9, 10)) == 16,
    "11": simplify((sqrt(13) - sqrt(7)) * (sqrt(13) + sqrt(7))) == 6,
    "12": simplify((sqrt(45) - sqrt(5)) * sqrt(5)) == 10,
    "13": abs(N(root(10, 5) * root(16, 5) / root(5, 5), 30) - 2) < 1e-25,
    "14": simplify(a ** R(65, 100) * a ** R(60, 100) / a ** R(25, 100)).subs(a, 12) == 12,
    "15": simplify(sqrt((sqrt(5) - 3) ** 2) + sqrt(5)) == 3,
    "16": sqrt(2 * R(1, 2) * 8100) == 90,
    "17": 2**300 < 3**200 and N(sqrt(7) + sqrt(10)) > N(sqrt(3) + sqrt(14)),
    "18": abs(N(sqrt(7 + 4 * sqrt(3)) - sqrt(7 - 4 * sqrt(3)) - 2 * sqrt(3), 30)) < 1e-25,
    "19": abs(sum(N(1 / (sqrt(n + 1) + sqrt(n)), 30) for n in range(1, 100)) - 9) < 1e-25,
    "20": all(Abs(t - 3) + Abs(t + 1) == 4 for t in (-1, R(-1, 3), 0, R(3, 2), 3))
    and all(sqrt(t**2 - 6 * t + 9) + sqrt(t**2 + 2 * t + 1) == 4 for t in (-1, 0, R(3, 2), 3)),
}
bad = [k for k, ok in checks.items() if not ok]
assert not bad, f"не сошлись: {bad}"
print(f"тема 02: сошлись все {len(checks)}")
