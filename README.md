# Partial Pocklington

Verify an integer's primality from a *partial* factorization of its predecessor.
This small Python module uses only the standard library. You supply distinct
prime powers and one modular witness per prime; you need not split the
remaining cofactor.

    >>> from pocklington import verify
    >>> verify(97, [(2, 4, 5)])
    True
    >>> verify(337, [(2, 3, 5), (3, 1, 2)])
    True
    >>> verify(337, [(2, 3, 5)])
    False
    >>> verify(9, [(2, 3, 2)])
    False

Rows are triples (q, e, a), meaning q to the power e divides n−1, with
witness a. Use plain Python integers, positive exponents and bases strictly
between 1 and n. For 2 use an empty iterable. A false result means that the
certificate failed, not that the number is necessarily composite.

## Why it works

Let F be the product of the certified prime powers. The verifier checks
F divides n−1, F² > n, and for each row:

* a^(n−1) is 1 modulo n;
* gcd(a^((n−1)/q) − 1, n) is 1.

For every prime divisor d of n, the multiplicative order of a modulo d
therefore divides n−1 but not (n−1)/q. This forces the full q-part of n−1
to divide that order, hence d−1. Since the primes are distinct, F divides
d−1, so every prime divisor exceeds the square root of n. That excludes
composite n. The bases need not coincide across rows.

Trial division is used to certify each q, so this implementation is for
small supplied factors. It is not a certificate generator. Test with Python
3.9+ using `python3 -B -m unittest -v` and `python3 -B -m doctest README.md`.

MIT license.
