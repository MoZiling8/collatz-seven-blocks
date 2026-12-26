"""Optional exact checks for the seven-block note. Python 3.10+, standard library.
The proof uses no finite search. Run this file with no arguments.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def check(condition, evidence):
    if not condition:
        raise ValueError(evidence)


def delta(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def weights(rows, y):
    """Return the five coefficients constructed in the proof."""
    q = [0] * 5
    for i in range(5):
        for j in range(i):
            if rows[i] == rows[j]:
                q[i], q[j] = 1, -1
                return 'repeat', q
    c = int(sum(a for a, b, d in rows) >= 3)
    big = [i for i, t in enumerate(rows) if t[0] == c]
    small = [i for i, t in enumerate(rows) if t[0] != c]
    if len(big) == 4:
        # P_11-P_10 = y(P_01-P_00)
        for i in big:
            _, b, d = rows[i]
            q[i] = (y, -y, -1, 1)[2 * b + d]
        return '4+1', q
    check((len(big), len(small)) == (3, 2), rows)
    pts = [(b, d * y**b) for a, b, d in rows]
    i, j, k = big
    r, s = small
    v = sub(pts[j], pts[i])
    w = sub(pts[k], pts[i])
    t = sub(pts[s], pts[r])
    q[j] = y**(1 - c) * delta(t, w)
    q[k] = y**(1 - c) * delta(v, t)
    q[i] = -q[j] - q[k]
    q[r] = y**c * delta(v, w)
    q[s] = -q[r]
    return '3+2', q


def check_relation(rows, y, q):
    check(any(q) and sum(q) == 0, (rows, q))
    # Check the stronger per-coordinate version of the final-column bound.
    ones = sum(t[0] for t in rows)
    for a, t in zip(q, rows):
        check(abs(a) <= 2 * y**min(2, ones - t[0]), (rows, y, q))
    for l in range(4):
        terms = [a * y**sum(t[:l]) for a, t in zip(q, rows)]
        check(sum(terms) == 0, (rows, l, q))
        if l < 3:
            check(sum(a * t[l] for a, t in zip(terms, rows)) == 0, (rows, l, q, 'constant'))


def triples():
    alphabet = list(product((0, 1), repeat=3))
    counts = Counter()
    for rows in product(alphabet, repeat=5):
        # Six points for polynomial identities of degree at most 5.
        for y in range(1, 7):
            label, q = weights(rows, y)
            check_relation(rows, y, q)
        counts[label] += 1
    check(sum(counts.values()) == 8**5, 'incomplete')
    print('All ordered lists of five triples:', sum(counts.values()), sorted(counts.items()))
    seven = Counter()
    for word in product((0, 1), repeat=7):
        rows = [word[r:r + 3] for r in range(5)]
        for y in (1, 3, 9, 3**100):
            label, q = weights(rows, y)
            check_relation(rows, y, q)
        seven[label] += 1
    print('All seven-letter words:', sum(seven.values()), sorted(seven.items()))
    trail = [''.join(w) for w in product('AB', repeat=5)
           if w[:2] == ('A', 'B') and len(set(zip(w, w[1:]))) == 4]
    check(trail == ['ABBAA'], trail)
    print('Distinct adjacent pairs starting AB:', trail)


def constants():
    check(F(4, 3)**3 < 3 and F(3, 4)**4 < F(2, 5), 'small lengths')
    check(3**12 > 2**19 and 3**31 < 2**50, 'small multiplier')
    check(F(27, 32)**4 + F(9, 16)**4 < F(2, 3), 'intermediate')
    check(F(9, 8)**9 < 3 and F(4, 3)**10 > 2 and F(3, 2)**10 > 6, 'large')
    check(F(9, 8)**2 < F(4, 3) < F(3, 2), 'dominance')
    check(F(2, 3**4) + F(4, 9 * 27) == F(10, 243), 'sum of weights')
    check(F(3, 2)**4 * F(4, 3)/8 == F(27, 32), 'final ratio')
    print('Exact rational inequalities: OK')


def step(x):
    return (3 * x + 1) // 2 if x%2 else x // 2


def first_visit(x):
    """Require a witnessed visit before invoking the conditional corollary."""
    for j in range(1001):
        if x in (1, 2):
            return j
        x = step(x)
    raise ValueError("Visit not observed within the finite test budget")


def example():
    z = 27
    orbit = [z]
    for _ in range(69):
        z = step(z)
        orbit.append(z)
    check(orbit[10:61:10] == [182, 395, 283, 1822, 433, 35], orbit)
    check(orbit[68] == 4 and first_visit(27) == 69, orbit)
    check(F(4, 3)**11 < 27 < F(4, 3)**12, "threshold")
    counts = []
    for b in range(69, 72):
        z = 27
        words = set()
        for _ in range(7):
            bits = []
            for _ in range(b):
                bits.append(z % 2)
                z = step(z)
            words.add(tuple(bits))
        counts.append(len(words))
    check(counts == [3, 2, 3], counts)
    print("First visit for x=27: 69. Counts for lengths 69, 70, 71:", counts)


def samples():
    n = small = applicable = 0
    visits = {}
    for b in range(1, 41):
        for x in range(1, 4**b // 3**b + 1):
            z = x
            starts = []
            labels = set()
            for _ in range(7):
                starts.append(z)
                word = 0
                for j in range(b):
                    word |= (z & 1) << j
                    z = step(z)
                labels.add(word)
                if len(labels) > 2:
                    break
            n += 1
            if len(labels) <= 2:
                small += 1
                check(len(set(starts[:3])) <= 2 and len(set(starts + [z])) <= 2,
                      (b, x, "two labels"))
                check(starts[3] == starts[1], (b, x, "period"))
            else:
                check(len(set(starts[:3])) == 3, (b, x, "three labels"))
            if x > 2:
                if x not in visits:
                    visits[x] = first_visit(x)
                prediction = b % 2 == 0 and visits[x] <= b
                check((len(labels) <= 2) == prediction, (b, x, "criterion"))
                check(len(labels) != 1, (b, x, "one label"))
                applicable += 1
    check(n == 397724, ("sample count", n))
    print("All starts x <= (4/3)^b, lengths 1 through 40:", n)
    print("Of these, at most two labels:", small)
    print("First-visit criterion checked for x > 2:", applicable)


def lifted():
    # Independently realize all label orders. Adding 2**j to x keeps the
    # first j parities and adds 3**(number of previous odd inputs) to T^j(x).
    n = 0
    for b in (24, 40):
        m = 2**b
        for low in ('0' + '1' * (b - 1), '00' + '1' * (b - 2)):
            high = '1' * (b - 1) + '0'
            N = 3**high.count('1')
            y = N // 3**low.count('1')
            check(N * 3**b > m * y * 4**b, 'both multipliers above Q')
            for word in product(range(2), repeat=7):
                t = ''.join((high, low)[a] for a in word)
                x = z = 1 << len(t)
                power = 1
                for j, bit in enumerate(t):
                    if z % 2 != int(bit):
                        x += 1 << j
                        z += power
                    if z & 1:
                        power *= 3
                    z = step(z)
                u = x
                starts = []
                for j, bit in enumerate(t):
                    if j % b == 0:
                        starts.append(u)
                    check(u % 2 == int(bit), 'replay of the prescribed parity word')
                    u = step(u)
                starts.append(u)
                check(u == z and len(set(starts)) == 8 and 3**b * x > 4**b, 'real orbit')
                rows = [word[r:r + 3] for r in range(5)]
                _, q = weights(rows, y)
                zz = [sum(q[r] * y**sum(word[r:r + l]) * starts[r + l]
                        for r in range(5)) for l in range(4)]
                check(all(m * zz[l + 1] == N * zz[l] for l in range(3)), (word, zz))
                check(zz[0] != 0 and zz[0] % m**3 == 0, 'nonvanishing and divisibility')
                n += 1
    check(n == 512, 'lift count')
    print('Prescribed seven-block prefixes with equal or unequal slopes:', n)

if __name__ == '__main__':
    triples()
    constants()
    samples()
    example()
    lifted()
    print('PASS. These checks are independent of the general proof.')
