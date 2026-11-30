"""Minimal executable example for the compact research-preview API."""

from profile_calibration import (
    __version__,
    direct_standardized_interval,
    empirical_bernstein_lower,
    empirical_bernstein_upper,
    select_candidates,
    sequential_certify,
)


def main() -> None:
    observations = [0.08, 0.11, 0.14, 0.10, 0.09, 0.13] * 40
    lower = empirical_bernstein_lower(observations, low=0.0, high=0.2, alpha=0.05)
    upper = empirical_bernstein_upper(observations, low=0.0, high=0.2, alpha=0.05)

    target_interval = direct_standardized_interval(
        mass_lower=[0.35, 0.55],
        mass_upper=[0.45, 0.65],
        outcome_lower=[0.10, 0.30],
        outcome_upper=[0.20, 0.40],
    )

    selected = select_candidates(
        scores=[
            [0.40, 0.12, 0.18],
            [0.24, 0.23, 0.21],
            [0.31, 0.16, 0.27],
        ],
        family_size=2,
    )

    decision = sequential_certify(
        checkpoints=[8_192, 16_384, 32_768],
        alpha_spending=[0.01, 0.01, 0.01],
        evaluator=lambda labels, alpha: labels >= 16_384 and alpha <= 0.01,
    )

    print(f"profile_calibration={__version__}")
    print(f"bounded_mean_interval=({lower:.6f}, {upper:.6f})")
    print(f"target_interval={target_interval}")
    print(f"selected_candidates={selected}")
    print(f"sequential_decision={decision}")


if __name__ == "__main__":
    main()