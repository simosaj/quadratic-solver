import math
def solve(a,b,c):
    if a == 0 and b != 0:
        s = ((-c)/b)
        return s
    if a == 0 and b == 0 and c != 0:
         return ()
    if a == 0 and b == 0 and c == 0:
             raise ValueError("tous les reels sont solutions")
    
    delta = (b*b)-(4*a*c)
    if delta == 0:
        return [(-b)/(2*a)]
    if delta > 0:
        return ((-b-math.sqrt(delta))/(2*a),(-b+math.sqrt(delta))/(2*a))
    if delta < 0:
            return ()
    else:
        return (0,0)