"""Acceptance checks for pairing aggregate estimates without recoding scales."""

from dataclasses import replace
from decimal import Decimal

import pytest

from dialogue_lab.perception import (
    Aggregate,
    ComparisonKey,
    ResponseScale,
    checked_values,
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
