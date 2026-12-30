"""Check exact mixed erasure covariance, GHZ parity and dyadic resources."""
from itertools import product
import math
import numpy as np


def covariance():
    cones = [set([i]) for i in range(8)]
    for layer in [[(0, 1), (2, 3), (4, 5), (6, 7)], [(0, 2), (1, 3), (4, 6)]]:
        for C in cones:
            for u, v in layer:
                if u in C or v in C:
                    C.update((u, v))
    eta = .41
    clean = {0}
    noisy = sorted(set(range(8)) - clean)
    A = [i for i, C in enumerate(cones) if C & clean]
    assert len(A) == 4
    empirical = np.zeros((8, 8))
    for flags in product((0, 1), repeat=len(noisy)):
        E = {i for i, flag in zip(noisy, flags) if flag}
        mass = eta**len(E) * (1-eta)**(len(noisy)-len(E))
        x = np.array([1 - int(C <= E) / eta**len(C) for C in cones])
        empirical += mass * np.outer(x, x)
    expected = np.zeros_like(empirical)
    for i, C in enumerate(cones):
        for j, D in enumerate(cones):
            if i in A or j in A:
                expected[i, j] = int(i in A and j in A)
            else:
                expected[i, j] = eta**(-len(C & D)) - 1
    assert expected[4, 6] > 0
    assert np.max(np.abs(empirical - expected)) < 1e-12


def parity(f, d):
    L = 2**d
    leaders = list(range(0, f, L))
    assert len(leaders) <= 10
    rounds = [[] for _ in range(d)]
    for i in leaders:
        for j in range(d):
            for x in range(2**j):
                y = i+x+2**j
                if y < min(f, i+L):
                    rounds[j].append((i+x, y))
    bits = [1]*f
    for layer in reversed(rounds):
        assert len({i for edge in layer for i in edge}) == 2*len(layer)
        for u, v in layer:
            bits[v] ^= bits[u]
    assert [i for i, bit in enumerate(bits) if bit] == leaders
    for theta in (.04, .59, 2.83):
        for offset in (0., -math.pi / 2):
            phase = np.exp(1j*(f*theta+offset))
            mean = total = 0
            for z in product((1, -1), repeat=len(leaders)):
                sign = math.prod(z)
                prob = abs(1 + sign * phase)**2 / 2**(len(leaders)+1)
                total += prob
                mean += sign * prob
            assert abs(total-1) < 1e-12 and abs(mean-phase.real) < 1e-12


def allocation():
    assert 48 * math.sin(math.pi / 8)**2 / 4 > math.log(4)
    cases = 0
    for N in (100003, 2**23+11, 10**10+7):
        for s in (N, N//3, N//17, N//127):
            if s < 100 * (1+math.log2(N))**2:
                continue
            for d in range(12):
                L = 2**d
                M = min(N, s*L)
                J = (M//392).bit_length()-1
                sensors = leaders = 0
                for j in range(J+1):
                    f = 2**j
                    count = 2*(1+48*(J-j))
                    sensors += count*f
                    leaders += count*((f+L-1)//L)
                assert 2*sensors <= M and leaders <= s
                assert 784 * 2**J > M
                cases += 1
    print("Feasible dyadic schedules checked", cases)


if __name__ == "__main__":
    covariance()
    for pair in ((6, 0), (13, 2), (37, 3), (11, 4)):
        parity(*pair)
    allocation()
