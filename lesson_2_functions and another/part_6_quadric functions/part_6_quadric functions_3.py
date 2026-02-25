def quadratic_intersections(a1, b1, c1, a2, b2, c2) -> set[tuple[float, float]]:
    a, b, c = a1 - a2, b1 - b2, c1 - c2
    if a:
        d = b ** 2 - 4 * a * c
        root = {(-b - d ** 0.5) / 2 / a, (-b + d ** 0.5) / 2 / a} if d >= 0 else set()
    elif b:
        root = {-c / b}
    else:
        root = set()
    return {(x, a1 * x ** 2 + b1 * x + c1) for x in root}
