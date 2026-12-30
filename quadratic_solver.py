def quadratic_solver(a, b, c):\
    """This is a quadratic solver function that uses the quadratic formula and returns the roots. works for complex too, but gives it in written form and not evaluated"""
    if a == 0:
        print("invalid input, a can't be zero")
    else:
        roota, rootb = -b/(2*a) + (((b*b)-4*a*c)**0.5)/(2*a), -b/(2*a) - (((b*b)-4*a*c)**0.5)/(2*a)
        if type(roota) == complex:
            roota = f"{-b}/{(2*a)} + √{((b*b)-4*a*c)}/{2*a}"
        if type(rootb) == complex:
            rootb =  f"{-b}/{(2*a)} - √{((b*b)-4*a*c)}/{2*a}"
        return roota, rootb
