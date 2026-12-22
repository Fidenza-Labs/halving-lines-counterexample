"""Independent exact check by sorting line intersections in the dual plane.

Requires points.csv in the same directory, Python 3.8+, no other files.
Each event is a rational slope. At a halving event the two lines trade
places at ranks 15 and 16. No determinant routine from verify.py is used.
"""
import csv
from fractions import Fraction
from itertools import combinations, groupby
from pathlib import Path


def read_points():
    with Path(__file__).with_name("points.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [int(row["id"]) for row in rows] != list(range(1,31)):
        raise ValueError("Expected consecutive labels 1 through 30")
    return [[(int(r[key+"_x"]), int(r[key+"_y"])) for r in rows] for key in "AB"]


def sweep(points):
    n = len(points)
    # The shear (x,y) -> (x + M*y,y) has determinant 1. For integer inputs
    # this choice makes the first coordinates different for distinct points.
    M = max(x for x,y in points) - min(x for x,y in points) + 1
    u = [x+M*y for x,y in points]
    if len(set(u)) != n or n != 30:
        raise ValueError("Expected 30 different points")
    by_x = sorted(range(n), key=u.__getitem__)
    order = by_x[::-1]  # Bottom to top of the lines u_i*t - y_i at t -> -infinity.
    slope = {(i,j):Fraction(points[j][1]-points[i][1],u[j]-u[i])
             for i,j in combinations(by_x,2)}
    events = sorted((v,i,j) for (i,j),v in slope.items())
    profile = [0]*15
    halves = []
    for time, group in groupby(events, key=lambda item:item[0]):
        seen = set()
        for _,i,j in group:
            if i in seen or j in seen:
                raise ValueError("Collinear triple at slope " + str(time))
            seen.update([i,j])
            k = order.index(j)
            if k+1 >= n or order[k+1] != i:
                raise ArithmeticError("Expected an adjacent exchange")
            profile[min(k,28-k)] += 1
            if k == 14:
                lo = sorted(v+1 for v in order[:k])
                hi = sorted(v+1 for v in order[k+2:])
                halves.append((i+1,j+1,lo,hi) if i<j else (j+1,i+1,hi,lo))
            order[k],order[k+1] = i,j
    if order != by_x or sum(profile) != 435:
        raise ArithmeticError("Incomplete sweep")

    # For increasing sheared abscissas, a triple turns left when consecutive
    # slopes increase. The four signed cofactors of an affine dependence
    # split 2 against 2 exactly for a convex quadruple.
    def turn(a,b,c):
        return 1 if slope[a,b] < slope[b,c] else -1
    convex = sum(turn(b,c,d)-turn(a,c,d)+turn(a,b,d)-turn(a,b,c) == 0
                 for a,b,c,d in combinations(by_x,4))
    return dict(profile=profile, halving=sorted(halves), convex=convex)


if __name__ == "__main__":
    for name,p,expected in zip("AB",read_points(),[(9726,69),(9758,70)]):
        result = sweep(p)
        count = (result["convex"],len(result["halving"]))
        if count != expected:
            raise ArithmeticError(f"Unexpected counts for {name} {count}")
        print(name, "convex quadruples", count[0], "central exchanges", count[1])
        print(name, "profile", *result["profile"])
