def quadratic(x1, x2):
    b = -x1 - x2
    c = x1 * x2
    return "x^2{}{}{}{}{}{}{} = 0".format(' + ' * (b > 0),
                                    ' - ' * (b < 0),
                                    str(abs(b)) * (abs(b) > 1),
                                    'x' * (b != 0),
                                    ' + ' * (c > 0),
                                    ' - ' * (c < 0),
                                    str(abs(c)) * (c != 0)
                                   )
