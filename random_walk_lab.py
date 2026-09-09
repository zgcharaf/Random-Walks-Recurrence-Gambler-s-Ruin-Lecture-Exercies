"""Finite gambler's ruin: exact recurrences and seeded Monte Carlo.

Run with Python 3.9+; uses only the standard library. No external data needed.
"""

import math
import random
import statistics


def _validate(i, m, p):
    if not isinstance(m, int) or not isinstance(i, int) or m < 2:
        raise ValueError("m must be an integer >= 2; i must be an integer")
    if not 0 <= i <= m or not 0 < p < 1:
        raise ValueError("require 0 <= i <= m and 0 < p < 1")


def exact_values(i, m, p):
    """Return (ruin probability, expected duration), solving the tridiagonal system.

    Boundary values are r[0]=1, r[m]=0 and d[0]=d[m]=0.
    This avoids subtracting nearly equal terms near p=1/2.
    """
    _validate(i, m, p)
    if i in (0, m):
        return (float(i == 0), 0.0)
    q = 1 - p
    upper = [0.0] * (m - 1)
    ruin = [0.0] * (m - 1)
    duration = [0.0] * (m - 1)
    for k in range(m - 1):
        denominator = 1.0 if k == 0 else 1.0 + q * upper[k - 1]
        upper[k] = -p / denominator if k < m - 2 else 0.0
        ruin[k] = (q if k == 0 else q * ruin[k - 1]) / denominator
        duration[k] = (1.0 if k == 0 else 1.0 + q * duration[k - 1]) / denominator
    for k in range(m - 3, -1, -1):
        ruin[k] -= upper[k] * ruin[k + 1]
        duration[k] -= upper[k] * duration[k + 1]
    return ruin[i - 1], duration[i - 1]


def simulate(i, m, p, paths=10000, cap=10000, seed=2026):
    """Report censoring explicitly; never discard unfinished paths."""
    _validate(i, m, p)
    if not isinstance(paths, int) or not isinstance(cap, int) or paths < 2 or cap < 1:
        raise ValueError("paths must be an integer >= 2 and cap an integer >= 1")
    rng = random.Random(seed)
    ruined = censored = 0
    durations = []
    for _ in range(paths):
        x, steps = i, 0
        while 0 < x < m and steps < cap:
            x += 1 if rng.random() < p else -1
            steps += 1
        ruined += x == 0
        censored += 0 < x < m
        durations.append(steps)
    return {
        "paths": paths,
        "censored": censored,
        "ruin_fraction_lower": ruined / paths,
        "ruin_fraction_upper": (ruined + censored) / paths,
        "mean_capped_duration": statistics.mean(durations),
        "duration_standard_error": statistics.stdev(durations) / math.sqrt(paths),
    }


def check_recurrences():
    """Check boundaries, fair-game identities, and first-step equations."""
    for m in (2, 5, 10, 20):
        for p in (0.2, 0.49, 0.5, 0.51, 0.8):
            values = [exact_values(i, m, p) for i in range(m + 1)]
            assert values[0] == (1.0, 0.0)
            assert values[m] == (0.0, 0.0)
            for i in range(1, m):
                r, d = values[i]
                assert 0 <= r <= 1 and d >= 0
                assert math.isclose(r, p * values[i + 1][0] + (1-p) * values[i-1][0], abs_tol=1e-10)
                assert math.isclose(d, 1 + p * values[i+1][1] + (1-p) * values[i-1][1], abs_tol=1e-9)
                if p == 0.5:
                    assert math.isclose(r, 1-i/m, abs_tol=1e-12)
                    assert math.isclose(d, i*(m-i), abs_tol=1e-10)


if __name__ == "__main__":
    check_recurrences()
    print("Boundary, recurrence, and fair-game checks passed.")
    print("Starting capital i=4, upper boundary m=10; 10,000 paths per case.")
    for p in (0.4, 0.5, 0.6):
        r, d = exact_values(4, 10, p)
        result = simulate(4, 10, p)
        print(f"\np={p:.1f}: exact ruin={r:.6f}, exact mean duration={d:.6f}")
        print(result)
    print("\nThe ruin interval above reflects censoring, not a confidence interval.")
    print("With zero censoring it collapses to the empirical ruin fraction.")
    print("Monte Carlo estimates still have sampling error; change the seed and path count.")
