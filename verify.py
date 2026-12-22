"""Verify the two 30-point drawings. Python 3.8+, standard library only.

Run  python3 verify.py  for the proof counts, or add  --pairs  to print
every halving pair and both open sides. All printed labels start at 1.
The universal lower bound of 9726 is Theorem 2 of Cetina et al. (2011).
https://doi.org/10.1016/j.disc.2011.03.030
"""
from itertools import combinations
from math import comb
import sys


# A comes from Rhys Chappell's rcn-records, records/n030.asc.
# https://github.com/rhyschappell/rcn-records/blob/main/records/n030.asc
A = [
    (590,1274), (651,1222), (671,1247), (706,1225), (771,1243),
    (974,1232), (1391,1234), (720,1230), (1474,1234), (1190,1236),
    (613,1173), (622,1268), (590,1281), (585,1329), (540,1388),
    (504,1467), (465,1536), (580,1334), (454,1556), (473,1521),
    (667,1250), (599,1218), (607,1168), (544,1102), (442,852),
    (149,295), (31,60), (532,1067), (0,0), (74,143)
]

# B is the integer witness. The search is unnecessary for verification.
B = [
    (10000,0), (6396,2804), (6253,2917), (6112,3019), (5825,3260),
    (5727,3308), (5666,3332), (5149,3830), (5277,3704), (5007,3781),
    (4521,3598), (3569,5467), (4264,4652), (3623,5201), (4087,4390),
    (3652,3427), (3645,3760), (3216,3036), (3028,6114), (3455,5586),
    (3609,5264), (3219,5833), (3421,3369), (2791,2740), (2300,2204),
    (2784,6419), (2875,6298), (1463,1430), (0,10000), (0,0)
]


def check(points):
    if len(points) != 30 or any(len(p) != 2 or any(type(x) is not int for x in p)
                                for p in points):
        raise ValueError("Expected 30 integer points")

    def det(i, j, k):
        x, y = points[i]
        u, v = points[j]
        a, b = points[k]
        return (u-x)*(b-y) - (v-y)*(a-x)

    indices = range(30)
    minimum = min(abs(det(*t)) for t in combinations(indices, 3))
    if minimum == 0:
        raise ValueError("Repeated point or collinear triple")

    edges = list(combinations(indices, 2))
    profile = [0]*15
    halving = []
    for i, j in edges:
        left = [k+1 for k in indices if det(i, j, k) > 0]
        right = [k+1 for k in indices if det(i, j, k) < 0]
        if len(left) + len(right) != 28:
            raise ValueError("Invalid line")
        profile[min(len(left), len(right))] += 1
        if len(left) == len(right) == 14:
            halving.append((i+1, j+1, left, right))

    # Proper crossings require the two strict straddling tests.
    crossings = sum(det(i,j,k)*det(i,j,l) < 0 and det(k,l,i)*det(k,l,j) < 0
                    for (i,j),(k,l) in combinations(edges, 2))
    by_profile = 3*comb(30,4) - sum(k*(28-k)*e for k,e in enumerate(profile))
    if crossings != by_profile or sum(profile) != 435 or len(halving) != profile[14]:
        raise ArithmeticError("Inconsistent counts")
    return dict(minimum=minimum, profile=profile, crossings=crossings, halving=halving)


def main():
    for name, points, expected in (("A", A, (2,9726,69)), ("B", B, (74,9758,70))):
        r = check(points)
        summary = (r["minimum"], r["crossings"], len(r["halving"]))
        if summary != expected:
            raise ArithmeticError(f"Unexpected counts for {name} {summary}")
        print(name, "min_abs_det", summary[0], "crossings", summary[1], "halving", summary[2])
        print(name, "profile", *r["profile"])
        if "--pairs" in sys.argv:
            print("Drawing | endpoints | left | right")
            for i, j, left, right in r["halving"]:
                print(name, "|", i, j, "|", *left, "|", *right)


if __name__ == "__main__":
    main()
