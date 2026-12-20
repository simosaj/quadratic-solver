import math
def solve(a,b,c):
    delta = (b*b)-(4*a*c)
    if delta == 0:
        return [(-b)/2*a]
    if delta > 0:
        return [(-b-math.sqrt(delta))/2*a,(-b+math.sqrt(delta))/2*a]
    if delta < 0:
            return []
    else:
        return [0,0]