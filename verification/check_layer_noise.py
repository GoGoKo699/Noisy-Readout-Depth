#!/usr/bin/env python3
"""First-layer dilation and physical gate schedules for the noisy readout."""

from fractions import Fraction
from itertools import product
import math

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
H = (X + Z) / np.sqrt(2)
CNOT = np.eye(4)[[0, 1, 3, 2]]
PAULI = [I, X, Y, Z]
PAIRS = [np.kron(a, b) for a in PAULI for b in PAULI]


def check_gauge():
    """Start with actual first gates, including a purely two-body generator."""
    bell = CNOT @ np.kron(H, I)
    gates = [np.eye(4), bell, CNOT]
    rng = np.random.default_rng(1129)
    for _ in range(3):
        raw = rng.standard_normal((4, 4, 2))
        gates.append(np.linalg.qr(raw[:, :, 0] + 1j * raw[:, :, 1])[0])
    count = 0
    for q in (1e-9, 0.01, 1 / 3, 1.0):
        p = [1 - 3 * q / 4] + [q / 4] * 3
        weights = np.kron(p, p)
        w = np.vstack([np.sqrt(v) * a for v, a in zip(weights, PAIRS)])
        for index, gate in enumerate(gates):
            h = gate @ np.diag([1, 0, 0, -1]) @ gate.conj().T
            gauge = np.zeros((16, 16))
            for j, pauli in enumerate(PAIRS[1:], start=1):
                coefficient = np.trace(h @ pauli).real / 4
                left, right = j - j % 4, j % 4
                value = coefficient / (2 * math.sqrt(weights[left] * weights[right]))
                gauge[left, right] = gauge[right, left] = value
            residual = np.kron(gauge, np.eye(4)) @ w - w @ h
            assert np.linalg.norm(w.conj().T @ residual, 2) < 1e-12
            spectrum = np.linalg.eigvalsh(residual.conj().T @ residual)
            assert q * spectrum[-1] <= 120
            if index == 1:
                # Four equally likely single-error labels contribute to G^2.
                base = 1 / (4 * p[0] * p[1])
                expected = [base - 1, base - 1, base, base]
                np.testing.assert_allclose(spectrum, expected, rtol=1e-12, atol=1e-12)
            count += 1
    print(f"First-layer gauges: {count} pair and noise settings")


def check_compression():
    """Direct six-site amplitudes, with a fault after any compression step."""
    basis = np.arange(64)
    signs = np.array([1 if (i >> 3).bit_count() < 2 else -1 for i in range(64)])

    def cnot(v, src, dst):
        return v[basis ^ (((basis >> src) & 1) << dst)]

    count = reversed_z = 0
    for layer, site, error in product(range(1, 6), range(6), "XYZ"):
        for phase in (0, np.pi / 5, np.pi / 2, 2 * np.pi / 3, np.pi):
            state = np.zeros(64, dtype=complex)
            state[0] = 1 / np.sqrt(2)
            state[-1] = np.exp(1j * phase) / np.sqrt(2)
            for step in range(1, 6):
                state = cnot(state, 5 - step, 6 - step)
                if step == layer:
                    # Y is XZ up to a global phase.
                    if error in "YZ":
                        state *= 1 - 2 * ((basis >> site) & 1)
                    if error in "XY":
                        state = state[basis ^ (1 << site)]
            state = (state[basis ^ 1] + state * (1 - 2 * (basis & 1))) / np.sqrt(2)
            for src, dst in [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5)]:
                state = cnot(state, src, dst)
            mean = signs @ (abs(state) ** 2)
            if phase == 0:
                sign = round(mean)
                assert sign in (-1, 1)
                if error == "Z":
                    assert sign == 1 - 2 * (site < 6 - layer)
                    reversed_z += int(sign < 0)
            assert abs(mean - sign * np.cos(phase)) < 1e-12
            count += 1
    assert reversed_z == 15
    print(f"Six-site compression: {count} fault and phase settings, {reversed_z}/30 Z reversals")


def line_after_hadamards():
    """Three adjacent cells on a line. Include every physical SWAP."""
    layers = [[("CX", 6 * k + j, 6 * k + j + 1) for k in range(3)] for j in range(2)]

    def route(src, dst):
        step = 1 if dst > src else -1
        path = [("SWAP", k, k + step) for k in range(src, dst - step, step)]
        for gate in path + [("CX", dst - step, dst)] + path[::-1]:
            layers.append([gate])

    for j in range(3):
        for k in (2, 1):
            route(6 * k + j, 6 * (k - 1) + j)
        route(j, j + 3)
        for k in (0, 1):
            route(6 * k + j + 3, 6 * (k + 1) + j + 3)
    for layer in layers:
        assert len({i for _, a, b in layer for i in (a, b)}) == 2 * len(layer)
        assert all(abs(a - b) == 1 for _, a, b in layer)
    assert 5 + len(layers) == 7 + 3 * (22 * 2 + 5)
    return layers


def check_line():
    layers = line_after_hadamards()

    def run(raw, fault=None):
        bits = [0] * 18
        bits[::6] = raw
        for t, layer in enumerate(layers):
            for gate, a, b in layer:
                if gate == "SWAP":
                    bits[a], bits[b] = bits[b], bits[a]
                else:
                    bits[b] ^= bits[a]
            if fault and fault[0] == t:
                bits[fault[1]] ^= 1
        return [bits[6 * k + j + 3] for j in range(3) for k in range(3)]

    def majority(bits):
        return int(sum(sum(bits[i:i + 3]) >= 2 for i in (0, 3, 6)) >= 2)

    for raw in product((0, 1), repeat=3):
        parity = sum(raw) % 2
        ideal = run(raw)
        assert ideal == [parity] * 9
        locations = product(range(len(layers)), range(18))
        bad = [f for f in locations if majority(run(raw, f)) != parity]
        # A flip on the second copy propagates to the third on the next layer.
        assert bad == [(0, 1), (0, 7), (0, 13)]
        error = sum(
            Fraction(3 ** (9 - sum(mask)), 4 ** 9)
            for mask in product((0, 1), repeat=9)
            if majority([x ^ y for x, y in zip(ideal, mask)]) != parity
        )
        assert error == Fraction(1075, 16384)
    print(f"Three-cell line: 8 words, {18 * len(layers)} fault sites each, detector error {error}")


def check_idle_and_scaling():
    """Verify the coarse visibility by iterating the channel and test budgets."""
    for q in (0, 1e-6, 0.01, 1):
        rho = (I + X) / 2
        for t in range(1, 155):
            rho = (1 - q) * rho + q * I * np.trace(rho) / 2
            assert abs(np.trace(X @ rho) - (1 - q) ** t) < 1e-12
    p = 0.1
    cp = -math.log(2 * math.sqrt(p * (1 - p)))
    for exponent in (40, 60, 80):
        n = 2 ** exponent
        q = 1 / n
        b = math.ceil(2 * math.log(1 + n))
        t = 7 + 3 * (22 * (b - 1) + 5)
        blocks = n // (6 * b)
        error = 42 * b * q + 3 * (2 * b * t * q + math.exp(-cp * b) / 2) ** 2
        assert q * t < 0.5 and blocks * (6 * b) >= n - 6 * b
        assert math.floor(n / (512 * b)) * error <= 1 / 8
    print("Idle visibility: 616 channel iterations, 3 large line budgets")


if __name__ == "__main__":
    check_gauge()
    check_compression()
    check_line()
    check_idle_and_scaling()
