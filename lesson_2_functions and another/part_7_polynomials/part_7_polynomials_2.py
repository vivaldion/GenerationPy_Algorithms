def polynomial(p: tuple[int]) -> str:
    res = ''
    for i, coef in enumerate(p, -len(p)+1):
        if coef != 0:
            res += '{}{}{}{}'.format(('-','+')[coef > 0],
                                     str(abs(coef))*(abs(coef) != 1 or i == 0),
                                     'x'*(abs(i) > 0),
                                     f'^{str(-i)}'*(abs(i) > 1))
    return res.strip('+')