def solve(a, b, c):
    d = b * b - 4 * a * c
    return {(-b + i * d ** 0.5) / (2 * a) for i in (-1, 1) if d >= 0}

