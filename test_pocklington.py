import math
import unittest
from pocklington import verify


def factor(n):
    out = []
    d = 2
    while n > 1:
        e = 0
        while n % d == 0:
            e += 1
            n //= d
        if e:
            out.append((d, e))
        d += 1
    return out


class TestPocklington(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(verify(2, []))
        self.assertTrue(verify(97, [(2, 4, 5)]))
        self.assertTrue(verify(211, ((q, 1, 2) for q in (3, 5))))
        self.assertTrue(verify(337, [(2, 3, 5), (3, 1, 2)]))
        self.assertFalse(verify(337, [(2, 3, 5)]))

    def test_malformed(self):
        for row in (None, (2,), "bad", (False, 2, 5), (2, True, 5),
                    (2, 4, 5.0), (2, 0, 5), (2, 10**40, 5), (2, 6, 5),
                    (4, 2, 5), (2, 4, 1), (2, 4, 97), (2, 4, 4)):
            self.assertFalse(verify(97, [row]))
        self.assertFalse(verify(97, [(2, 2, 5), (2, 2, 5)]))
        self.assertFalse(verify(2, [(2, 1, 2)]))
        for n in (-7, 0, 1, None, 2.0, True):
            self.assertFalse(verify(n, []))

    def test_pseudoprimes(self):
        for n in (341, 561, 1105, 1729, 2465, 2821, 6601):
            for a in range(2, 40):
                self.assertFalse(verify(n, [(q, e, a) for q, e in factor(n - 1)]))

    def test_all_small(self):
        # Produce witnesses independently; the expected answer comes from
        # trial division of n, not the verifier or its factor checks.
        for n in range(3, 4097):
            expected = all(n % j for j in range(2, math.isqrt(n) + 1))
            rows = []
            for q, e in factor(n - 1):
                base = next((a for a in range(2, min(n, 100))
                             if pow(a, n - 1, n) == 1 and
                             math.gcd(pow(a, (n - 1)//q, n) - 1, n) == 1), 2)
                rows.append((q, e, base))
            self.assertEqual(verify(n, rows), expected, n)


if __name__ == "__main__":
    unittest.main()
