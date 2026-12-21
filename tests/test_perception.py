"""Acceptance checks for pairing aggregate estimates without recoding scales."""

from dataclasses import replace
from decimal import Decimal
from fractions import Fraction

import pytest

from dialogue_lab.perception import (
    Aggregate,
    BinnedAggregate,
    ComparisonKey,
    Moment,
    ResponseScale,
    absolute_error,
    checked_values,
    distribution_overlap,
    signed_error,
)

KEY = ComparisonKey("10.7910/DVN/RX37FT V3.0", "Study 1", "Gun Control", "D", "R")
SCALE = ResponseScale(
    "RX37FT-study1-gun-control",
    tuple(range(11)),
    "Repeal 2nd amendment",
    "No restrictions on ownership of firearms",
)
# Values from the public means table (Dataverse file 10338416).
PERCEIVED = Aggregate(KEY, SCALE, "mean", Decimal("6.82"))
BENCHMARK = Aggregate(KEY, SCALE, "mean", Decimal("7.34"))


def test_accepts_source_comparison_in_input_order() -> None:
    assert checked_values(PERCEIVED, BENCHMARK) == (Decimal("6.82"), Decimal("7.34"))


@pytest.mark.parametrize(
    "mismatched_scale",
    [
        replace(SCALE, points=tuple(range(1, 12))),
        replace(SCALE, points=(0, 2, 4, 6, 8, 10)),
        replace(SCALE, low_anchor=SCALE.high_anchor, high_anchor=SCALE.low_anchor),
        replace(SCALE, wording_id="test-only-rewritten-prompt"),
    ],
    ids=[
        "shifted-range",
        "same-ends-different-bins",
        "reversed-anchors",
        "changed-wording",
    ],
)
def test_rejects_scales_before_returning_values(
    mismatched_scale: ResponseScale,
) -> None:
    with pytest.raises(ValueError, match="Response scales differ"):
        checked_values(PERCEIVED, replace(BENCHMARK, scale=mismatched_scale))


def test_rejects_different_comparison_keys() -> None:
    with pytest.raises(ValueError, match="Comparison keys differ"):
        checked_values(PERCEIVED, replace(BENCHMARK, key=replace(KEY, study="Study 2")))


def test_rejects_mean_vs_spread() -> None:
    with pytest.raises(ValueError, match="Compare average position"):
        checked_values(PERCEIVED, replace(BENCHMARK, moment="standard_deviation"))


@pytest.mark.parametrize(
    "value", [Decimal("NaN"), Decimal("Infinity"), Decimal("10.01")]
)
def test_rejects_invalid_values_without_echoing_them(value: Decimal) -> None:
    with pytest.raises(ValueError, match="finite and within scale bounds"):
        checked_values(PERCEIVED, replace(BENCHMARK, value=value))


@pytest.mark.parametrize(
    "observer,target,moment,perceived,reported,expected",
    [
        ("D", "R", "mean", "6.82", "7.34", "-0.52"),
        ("R", "D", "mean", "3.72", "3.73", "-0.01"),
        ("D", "R", "standard_deviation", "1.24", "2.59", "-1.35"),
        ("R", "D", "standard_deviation", "1.13", "2.68", "-1.55"),
    ],
)
def test_signed_error_from_public_study_1_aggregates(
    observer: str,
    target: str,
    moment: Moment,
    perceived: str,
    reported: str,
    expected: str,
) -> None:
    # Dataverse V3.0 tables 10338416 (mean) and 10338412 (spread).
    key = replace(KEY, observer_party=observer, target_party=target)
    guess = Aggregate(key, SCALE, moment, Decimal(perceived))
    benchmark = Aggregate(key, SCALE, moment, Decimal(reported))
    assert signed_error(guess, benchmark) == Decimal(expected)


def test_signed_error_preserves_positive_and_zero_differences() -> None:
    # Test-only scenarios, not additional study results.
    assert signed_error(replace(PERCEIVED, value=Decimal("8")), BENCHMARK) > 0
    assert signed_error(replace(PERCEIVED, value=BENCHMARK.value), BENCHMARK) == 0


def test_signed_error_cannot_bypass_scale_check() -> None:
    reversed_scale = replace(
        SCALE, low_anchor=SCALE.high_anchor, high_anchor=SCALE.low_anchor
    )
    with pytest.raises(ValueError, match="Response scales differ"):
        signed_error(PERCEIVED, replace(BENCHMARK, scale=reversed_scale))


def test_absolute_error_from_public_study_1_mean() -> None:
    assert absolute_error(PERCEIVED, BENCHMARK) == Decimal("0.52")


def test_absolute_error_does_not_cancel_opposite_directions() -> None:
    # Deliberately symmetric test fixtures, not additional study results.
    benchmark = replace(BENCHMARK, value=Decimal("5"))
    below = replace(PERCEIVED, value=Decimal("4"))
    above = replace(PERCEIVED, value=Decimal("6"))
    assert (
        abs((signed_error(below, benchmark) + signed_error(above, benchmark)) / 2) == 0
    )
    assert (
        absolute_error(below, benchmark) + absolute_error(above, benchmark)
    ) / 2 == 1
    assert absolute_error(replace(PERCEIVED, value=benchmark.value), benchmark) == 0


def test_absolute_error_still_rejects_mismatched_scales() -> None:
    other_scale = replace(SCALE, points=(0, 2, 4, 6, 8, 10))
    with pytest.raises(ValueError, match="Response scales differ"):
        absolute_error(PERCEIVED, replace(BENCHMARK, scale=other_scale))


# Bins and counts below are hand-checkable test fixtures, not survey findings.
TEST_SCALE = ResponseScale("fixture-only", (0, 1, 2), "Low", "High")
TEST_BINS = BinnedAggregate(KEY, TEST_SCALE, (2, 2, 0))


@pytest.mark.parametrize(
    "counts,expected",
    [
        ((4, 4, 0), Fraction(1)),
        ((0, 0, 8), Fraction(0)),
        ((2, 4, 2), Fraction(3, 4)),
    ],
    ids=["same-proportions-different-totals", "disjoint", "partly-shared"],
)
def test_distribution_overlap(counts: tuple[int, ...], expected: Fraction) -> None:
    benchmark = replace(TEST_BINS, counts=counts)
    assert distribution_overlap(TEST_BINS, benchmark) == expected
    assert distribution_overlap(benchmark, TEST_BINS) == expected


@pytest.mark.parametrize("counts", [(1, 1), (2, -1, 0), (0, 0, 0), (True, 2, 0)])
def test_rejects_invalid_or_incomplete_bins(counts: tuple[int, ...]) -> None:
    with pytest.raises(ValueError):
        replace(TEST_BINS, counts=counts)


def test_never_compares_bins_on_reversed_scales_or_different_samples() -> None:
    reversed_scale = replace(TEST_SCALE, low_anchor="High", high_anchor="Low")
    with pytest.raises(ValueError, match="Response scales differ"):
        distribution_overlap(TEST_BINS, replace(TEST_BINS, scale=reversed_scale))
    with pytest.raises(ValueError, match="Comparison keys differ"):
        distribution_overlap(
            TEST_BINS, replace(TEST_BINS, key=replace(KEY, study="Study 2"))
        )
