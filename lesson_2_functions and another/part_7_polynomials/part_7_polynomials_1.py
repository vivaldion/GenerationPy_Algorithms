from itertools import zip_longest, dropwhile

def polynomial_sum(coeffs1, coeffs2):
    c1 = reversed(coeffs1)
    c2 = reversed(coeffs2)
    result = tuple(sum(c) for c in zip_longest(c1, c2, fillvalue=0))

    return tuple(dropwhile(lambda c: c == 0, result[::-1]))