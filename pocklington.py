"""Check partial-factorization primality certificates with integer arithmetic."""

from math import gcd, isqrt


def _prime(q):
    """Deterministic trial division for the supplied small factors."""
    if q % 2 == 0:
        return q == 2
    return q > 1 and all(q % d for d in range(3, isqrt(q) + 1, 2))


def verify(n, rows):
    """Return True only for a valid certificate; False is inconclusive.

    n must be a built-in integer. rows must be an iterable of triples
    (prime, exponent, base). Bad rows return False. The sole certificate
    for 2 is empty.
    """
    if type(n) is not int or n < 2:
        return False
    remaining = n - 1
    seen = set()
    for row in rows:
        if not isinstance(row, (list, tuple)) or len(row) != 3:
            return False
        q, e, a = row
        if any(type(x) is not int for x in (q, e, a)):
            return False
        if not (2 <= q <= remaining and 1 <= e <= remaining.bit_length()):
            return False
        if not (1 < a < n) or q in seen:
            return False
        # Exact division also bounds intermediate sizes for oversized exponents.
        for _ in range(e):
            remaining, rem = divmod(remaining, q)
            if rem:
                return False
        if not _prime(q):
            return False
        seen.add(q)
        if pow(a, n - 1, n) != 1:
            return False
        if gcd(pow(a, (n - 1) // q, n) - 1, n) != 1:
            return False
    known = (n - 1) // remaining
    return n == 2 or known * known > n
