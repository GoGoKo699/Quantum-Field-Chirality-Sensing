"""Check reciprocal chirality when the static fields remain on during exchange."""

import numpy as np

from verify_protocol import A, Q_reverse, pauli, pauli_product, prob
from verify_robustness import swap_middle


def evolve(hamiltonian):
    values, vectors = np.linalg.eigh(hamiltonian)
    return (vectors * np.exp(-1j * values)) @ vectors.conj().T


def field_generator(fields):
    return sum(
        fields[site, axis] * pauli_product((site,), (operator,), 4) / 2
        for site in range(3)
        for axis, operator in enumerate(pauli)
    )


def rare_rates(fields, dwell, pulse_duration, area, swap):
    generator = field_generator(fields)
    free = evolve(dwell * generator)
    exchange = evolve(area * swap / 2 + pulse_duration * generator)
    forward = prob(exchange @ free @ A, Q_reverse)
    reverse = prob(free @ exchange @ A, Q_reverse)
    return forward, reverse


def contrast_bound(chirality, dwell, total, area):
    cubic = np.sin(area / 2)**2 * chirality * dwell * total**2 / 8
    radius = 3 * total
    remainder = 2 * abs(chirality) * dwell * total**2 * (
        radius * np.sinh(radius) + 3 * (np.cosh(radius) - 1)
    )
    return cubic, remainder


def check_constant_pulse(rng, swap):
    largest_reciprocal_residual = 0.0
    largest_pulse_only_residual = 0.0
    smallest_cubic_ratio = np.inf
    largest_cubic_ratio = -np.inf
    cases = 0
    total = 0.07 / 3

    for _ in range(60):
        fields = rng.normal(size=(3, 3))
        lengths = np.linalg.norm(fields, axis=1, keepdims=True)
        fields /= np.maximum(1, lengths)
        chirality = np.linalg.det(fields)

        if abs(chirality) < 0.025:
            continue

        for area in (np.pi / 2, np.pi, 3 * np.pi / 2):
            for dwell_fraction in (0.01, 0.3, 1.0):
                dwell = total * dwell_fraction
                pulse_duration = total - dwell
                forward, reverse = rare_rates(fields, dwell, pulse_duration, area, swap)
                reversed_field_forward, _ = rare_rates(-fields, dwell, pulse_duration, area, swap)
                pulse_only, reversed_pulse_only = rare_rates(fields, 0, pulse_duration, area, swap)
                largest_reciprocal_residual = max(
                    largest_reciprocal_residual, abs(reverse - reversed_field_forward)
                )
                largest_pulse_only_residual = max(
                    largest_pulse_only_residual, abs(pulse_only - reversed_pulse_only)
                )

                observed = forward - reverse
                cubic, remainder = contrast_bound(chirality, dwell, total, area)
                assert abs(observed - cubic) <= remainder
                assert np.sign(chirality) * observed >= abs(chirality) * dwell * total**2 / 32
                smallest_cubic_ratio = min(smallest_cubic_ratio, observed / cubic)
                largest_cubic_ratio = max(largest_cubic_ratio, observed / cubic)
                cases += 1

    assert cases > 0
    assert max(largest_reciprocal_residual, largest_pulse_only_residual) < 1e-13
    print(
        f"Finite exchange: {cases} cases. Largest reciprocal residual "
        f"{largest_reciprocal_residual:.3g}. Largest pulse-only residual "
        f"{largest_pulse_only_residual:.3g}. Exact-to-cubic ratios "
        f"{smallest_cubic_ratio:.6f}–{largest_cubic_ratio:.6f}."
    )


def check_shaped_reciprocity(swap):
    fields = np.array([[0.95, 0.1, 0.0], [0.25, 0.7, -0.1], [-0.2, 0.3, 0.7]])
    generator = field_generator(fields)
    free_time = 0.13
    pulse_segments = [(0.06, 0.25), (0.02, 2.35), (0.04, 0.55)]

    forward_at_reversed_field = evolve(-free_time * generator)
    for duration, exchange_area in pulse_segments:
        segment = evolve(exchange_area * swap / 2 - duration * generator)
        forward_at_reversed_field = segment @ forward_at_reversed_field

    reversed_control = np.eye(16, dtype=complex)
    for duration, exchange_area in reversed(pulse_segments):
        segment = evolve(exchange_area * swap / 2 + duration * generator)
        reversed_control = segment @ reversed_control
    reversed_control = evolve(free_time * generator) @ reversed_control

    forward_rate = prob(forward_at_reversed_field @ A, Q_reverse)
    reverse_rate = prob(reversed_control @ A, Q_reverse)
    assert abs(forward_rate - reverse_rate) < 1e-13
    print(f"Shaped-pulse reciprocal residual {abs(forward_rate - reverse_rate):.3g}.")


def main():
    swap = swap_middle()
    check_constant_pulse(np.random.default_rng(52116), swap)
    check_shaped_reciprocity(swap)


if __name__ == "__main__":
    main()
