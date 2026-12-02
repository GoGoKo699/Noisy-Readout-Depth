#!/usr/bin/env python3
"""Check finite circular-risk identities, integer budgets, and fringe recovery."""

from itertools import product
import math

import numpy as np


def wrap(angle):
    return (angle + np.pi) % (2 * np.pi) - np.pi


def unwrap(previous, quadrature_angle, frequency):
    return previous + wrap(quadrature_angle - frequency * previous) / frequency


def majority_error(size, p):
    probability = sum(
        math.comb(size, k) * p**k * (1 - p)**(size - k)
        for k in range(size // 2 + 1, size + 1)
    )
    if size % 2 == 0:
        probability += math.comb(size, size // 2) * (p * (1 - p))**(size // 2) / 2
    return probability


def global_plan(n, depth, p, grid_side=None, dimension=1):
    exponent = -math.log(2 * math.sqrt(p * (1 - p)))
    if grid_side is not None:
        assert n == grid_side**dimension
        log_cap = max(2, 2**dimension / exponent) + 1
        max_side = math.floor((log_cap * math.log1p(n))**(1 / dimension))
        side = min(1 + depth // (2 * dimension), max_side)
        size = side**dimension
        coarse_limit = (grid_side // 2) * grid_side**(dimension - 1)
        blocks = ((grid_side + 1) // 2 // side) * (grid_side // side)**(dimension - 1)
        assert 2 * dimension * (side - 1) <= depth
        assert blocks * size >= n / 2**(dimension + 1)
    else:
        log_cap = max(2, 1 / exponent) + 1
        size = min(2**(depth // 2), math.floor(log_cap * math.log1p(n)))
        coarse_limit = n // 2
        blocks = (n - coarse_limit) // size
        assert 2 * (size - 1).bit_length() <= depth
        assert blocks * size >= n / 4

    q = 1 - 2 * p
    coarse_repetitions = math.ceil(256 * size**2 * math.log1p(n) / q**2)
    assert 2 * coarse_repetitions <= coarse_limit
    block_error = majority_error(size, p)
    min_visibility = min(3 / 4, q)
    stage_exponent = min_visibility**2 * math.sin(math.pi / 8)**2 / 4
    repeat_slope = math.ceil((math.log(4) + 1) / stage_exponent)
    cap = min(blocks // (16 * (repeat_slope + 1)), max(1, int(1 / (8 * block_error))))
    top_level = cap.bit_length() - 1
    top_blocks = 2**top_level
    top_repetitions = blocks // (8 * top_blocks)
    schedule = [
        (2**j, top_repetitions + repeat_slope * (top_level - j))
        for j in range(top_level + 1)
    ]
    used_blocks = 2 * sum(group_blocks * repeats for group_blocks, repeats in schedule)
    assert used_blocks <= blocks
    assert used_blocks * size + 2 * coarse_repetitions <= n
    assert top_repetitions * (size * top_blocks)**2 <= n**2
    assert (1 - 2 * block_error)**top_blocks >= min_visibility - 1e-14
    return size, block_error, coarse_repetitions, schedule


def check_periodic_information():
    # Complete record of three independent noisy probes, with a biased estimate.
    theta = np.linspace(-np.pi, np.pi, 512, endpoint=False)
    offsets = np.array([0, -np.pi / 2, 0.37])
    visibility = 0.78
    average_risk = 0.0
    score_times_sine = 0.0
    average_fisher = 0.0
    for outcomes in product((-1, 1), repeat=len(offsets)):
        signs = np.array(outcomes)[:, None]
        phase = theta + offsets[:, None]
        probabilities = (1 + signs * visibility * np.cos(phase)) / 2
        derivatives = -signs * visibility * np.sin(phase) / 2
        likelihood = np.prod(probabilities, axis=0)
        score = np.sum(derivatives / probabilities, axis=0)
        estimate = 0.24 + math.atan2(outcomes[1], outcomes[0])
        angular_error = estimate - theta
        average_risk += np.mean(likelihood * (2 - 2 * np.cos(angular_error)))
        score_times_sine += np.mean(likelihood * score * np.sin(angular_error))
        average_fisher += np.mean(likelihood * score**2)

    cosine_mean = 1 - average_risk / 2
    assert math.isclose(score_times_sine, cosine_mean, abs_tol=2e-14)
    assert cosine_mean**2 <= average_fisher * average_risk
    assert average_risk >= 1 / (4 * (1 + average_fisher))


def check_lifts():
    phases = np.array([-np.pi + 1e-9, -1.7, 0.0, 2.35, np.pi - 1e-9])
    for size in (1, 3, 4, 9):
        for coarse_sign, angular_sign in product((-1, 1), repeat=2):
            coarse = wrap(phases + coarse_sign * np.pi / (8 * size))
            good = coarse
            frequencies = [size * 2**j for j in range(6)]
            for frequency in frequencies:
                target = wrap(frequency * phases + angular_sign * np.pi / 8)
                good = unwrap(good, target, frequency)
                assert np.max(np.abs(wrap(good - phases))) <= np.pi / (8 * frequency) + 1e-12
            for first_bad, first_frequency in enumerate(frequencies):
                estimate = coarse
                for j, frequency in enumerate(frequencies):
                    perturbation = angular_sign * np.pi / 8
                    if j >= first_bad:
                        perturbation = angular_sign * np.pi * (1 - 1e-9)
                    estimate = unwrap(estimate, wrap(frequency * phases + perturbation), frequency)
                assert np.max(np.abs(wrap(estimate - phases))) <= 9 * np.pi / (4 * first_frequency)


def quadrature_angle(rng, phase, visibility, repeats, trials):
    cosine = (1 + visibility * math.cos(phase)) / 2
    sine = (1 + visibility * math.sin(phase)) / 2
    x = 2 * rng.binomial(repeats, cosine, trials) / repeats - 1
    y = 2 * rng.binomial(repeats, sine, trials) / repeats - 1
    return np.angle(x + 1j * y)


def check_risk(rng, n, p, size, block_error, coarse_repeats, schedule):
    # Draw directly from the exact decoded parity law; old verifiers check the circuit.
    trials = 18000
    top_blocks, top_repeats = schedule[-1]
    scale = top_repeats * (size * top_blocks)**2
    maximum = 0.0
    for theta in (-np.pi, -1.73, -0.19, 0.0, 0.61, np.pi - 1e-6):
        estimate = quadrature_angle(rng, theta, 1 - 2 * p, coarse_repeats, trials)
        for blocks, repeats in schedule:
            frequency = size * blocks
            visibility = (1 - 2 * block_error)**blocks
            measured = quadrature_angle(rng, frequency * theta, visibility, repeats, trials)
            estimate = unwrap(estimate, measured, frequency)
        risk = float(np.mean(4 * np.sin(wrap(estimate - theta) / 2)**2))
        maximum = max(maximum, scale * risk)
    assert maximum <= 12
    print(f"  N={n}, block size={size}, levels={len(schedule)}: max scaled risk={maximum:.3f}")


def main():
    check_periodic_information()
    check_lifts()
    p = 0.05
    rng = np.random.default_rng(20261202)
    scenarios = (
        (2**18, 0, None, 1),
        (2**21, 4, None, 1),
        (2**24, 8, 4096, 2),
        (2**28, 12, 16384, 2),
    )
    for n, depth, side, dimension in scenarios:
        plan = global_plan(n, depth, p, side, dimension)
        check_risk(rng, n, p, *plan)
    print("Global phase-risk checks passed.")


if __name__ == "__main__":
    main()
