"""Check whether two public aggregates can be compared as-is."""

from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
from typing import Literal

Moment = Literal["mean", "standard_deviation"]


@dataclass(frozen=True)
class ComparisonKey:
    release: str
    study: str
    issue: str
    observer_party: str
    target_party: str


@dataclass(frozen=True)
class ResponseScale:
    # A source-specific wording revision ID, not a generic topic label.
    wording_id: str
    points: tuple[int, ...]
    low_anchor: str
    high_anchor: str

    def __post_init__(self) -> None:
        if not all(
            value.strip()
            for value in (self.wording_id, self.low_anchor, self.high_anchor)
        ):
            raise ValueError("Scale wording and both anchors must be documented.")
        if len(self.points) < 2 or any(
            a >= b for a, b in zip(self.points, self.points[1:])
        ):
            raise ValueError("Scale points must be distinct and in ascending order.")


@dataclass(frozen=True)
class Aggregate:
    key: ComparisonKey
    scale: ResponseScale
    moment: Moment
    value: Decimal


def checked_values(
    perceived: Aggregate, benchmark: Aggregate
) -> tuple[Decimal, Decimal]:
    """Return perceived and reported values in that order, or fail before use.

    The benchmark carries the key of the comparison it was selected for. Its
    value describes the target party's reports, never the observers' reports.
    Scale harmonization and transformations require a separate methods review.
    """
    if perceived.key != benchmark.key:
        raise ValueError(
            "Comparison keys differ; verify the sample, issue and parties."
        )
    if perceived.scale != benchmark.scale:
        raise ValueError("Response scales differ; a direct comparison is not valid.")
    if perceived.moment != benchmark.moment:
        raise ValueError(
            "Compare average position to average position or spread to spread."
        )

    points = perceived.scale.points
    lower, upper = Decimal(points[0]), Decimal(points[-1])
    if perceived.moment == "standard_deviation":
        # Use the full span as a conservative cap without assuming a sample base
        # or a population-vs-sample SD convention.
        lower, upper = Decimal(0), upper - lower
    values = (perceived.value, benchmark.value)
    if any(not value.is_finite() or not lower <= value <= upper for value in values):
        raise ValueError("Aggregate values must be finite and within scale bounds.")
    return values


def signed_error(perceived: Aggregate, benchmark: Aggregate) -> Decimal:
    """Subtract the reported benchmark from the perceived value after validation.

    For mean position, the sign indicates direction on the response scale. For
    spread, it indicates a wider (positive) or narrower (negative) estimate.
    The result is a difference between aggregate moments, not an individual
    error or a test of statistical significance.
    """
    guessed, reported = checked_values(perceived, benchmark)
    return guessed - reported


def absolute_error(perceived: Aggregate, benchmark: Aggregate) -> Decimal:
    """Return the size of a checked aggregate gap, without its direction.

    This is not the mean absolute error of individual respondents. Computing
    that would require information not present in the public moments tables.
    """
    return abs(signed_error(perceived, benchmark))


@dataclass(frozen=True)
class BinnedAggregate:
    key: ComparisonKey
    scale: ResponseScale
    counts: tuple[int, ...]

    def __post_init__(self) -> None:
        if len(self.counts) != len(self.scale.points):
            raise ValueError("Supply one count for every scale point, in order.")
        if any(type(count) is not int or count < 0 for count in self.counts):
            raise ValueError("Bin counts must be nonnegative integers.")
        if not sum(self.counts):
            raise ValueError("The distribution must have a positive total.")


def distribution_overlap(
    perceived: BinnedAggregate, benchmark: BinnedAggregate
) -> Fraction:
    """Sum shared probability mass on an identical, discrete response scale.

    Normalize each distribution separately. Zero is no shared mass, one is
    identical shares in every bin. Supply approved complete aggregates only;
    never substitute zero for missing or suppressed bins. This measure does
    not use distances between bins or compare the two parties to each other.
    """
    if perceived.key != benchmark.key:
        raise ValueError(
            "Comparison keys differ; verify the sample, issue and parties."
        )
    if perceived.scale != benchmark.scale:
        raise ValueError("Response scales differ; a direct comparison is not valid.")
    p_total, b_total = sum(perceived.counts), sum(benchmark.counts)
    return sum(
        (
            min(Fraction(p, p_total), Fraction(b, b_total))
            for p, b in zip(perceived.counts, benchmark.counts, strict=True)
        ),
        Fraction(0),
    )
