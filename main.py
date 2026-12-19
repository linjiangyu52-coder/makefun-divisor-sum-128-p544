"""Sigma for up to 128 integers below 2^62.

Cheap tests first, expensive ones last:
  1. one gcd against primorial chunks strips every prime factor below
     1000 without a Python-level loop over each prime,
  2. a deterministic Miller-Rabin test (seven bases proven below 2^64)
     settles primes and prime leftovers,
  3. perfect squares are factored through their root, and any other
     stubborn composite is split by Pollard's rho in Brent's form with
     the gcd batched over blocks of steps, restarting on a fresh
     polynomial constant whenever a cycle closes without a factor.
The divisor sum is the product of (p^(e+1)-1)/(p-1) over the
factorisation, in exact integers throughout (sums can pass 2^64).
"""

import os
from math import gcd, isqrt


def _chunks(limit=1000):
    sieve = bytearray(b"\x01") * limit
    primes = []
    for i in range(2, limit):
        if sieve[i]:
            primes.append(i)
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    chunks, prod, group = [], 1, []
    for p in primes:
        if prod > (1 << 512) // p:
            chunks.append((prod, group))
            prod, group = 1, []
        prod *= p
        group.append(p)
    chunks.append((prod, group))
    return chunks


CHUNKS = _chunks()
# Deterministic for n < 2^64 (Sinclair's seven bases).
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 1000:
        return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n, via Brent's cycle search."""
    seed = 1
    while True:
        seed += 1
        y = seed
        c = seed * 7 + 1
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = r - k
                if step > 256:
                    step = 256
                for _ in range(step):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        # Cycle closed on the whole modulus: retry with a fresh constant.


def collect(n, bag):
    if n == 1:
        return
    if is_prime(n):
        bag[n] = bag.get(n, 0) + 1
        return
    root = isqrt(n)
    if root * root == n:
        sub = {}
        collect(root, sub)
        for p, e in sub.items():
            bag[p] = bag.get(p, 0) + 2 * e
        return
    d = rho(n)
    collect(d, bag)
    collect(n // d, bag)


def sigma(x):
    bag = {}
    n = x
    for prod, group in CHUNKS:
        if n == 1 or group[0] * group[0] > n:
            break
        if gcd(n, prod) > 1:
            for p in group:
                while n % p == 0:
                    bag[p] = bag.get(p, 0) + 1
                    n //= p
    if n > 1:
        collect(n, bag)
    total = 1
    for p, e in bag.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    values = nums[1:1 + nums[0]]
    cache = {}
    lines = []
    for v in values:
        if v not in cache:
            cache[v] = sigma(v)
        lines.append(str(cache[v]))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
