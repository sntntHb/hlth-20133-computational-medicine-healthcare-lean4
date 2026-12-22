import random
from fractions import Fraction
rng = random.Random(20133)
for _ in range(5000):
    P = Fraction(rng.randint(100, 5000), 1); r1 = Fraction(rng.randint(1, 15), 100); r0 = r1 + Fraction(rng.randint(1, 25), 100)
    assert P * r0 - P * r1 == P * (r0 - r1) > 0
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 250), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(8000, 40) - Fraction(8000, 200) == 160
print("HLTH-20133 VERIFY_ALL_PASS (5000 trials)")
