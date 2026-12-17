"""Checks for input safety, denominators and deterministic aggregate outputs."""

import json
from io import StringIO
from pathlib import Path

import pytest

from dialogue_lab import overlap, render

ROOT = Path(__file__).resolve().parents[1]


def test_group_code_and_blank_response() -> None:
    groups = overlap.collect(
        StringIO(
            "pid3,CC24_321c,commonweight,unused\n1,1,2,ignored\n1,NA,3,ignored\n2,2,1,ignored\n"
        )
    )
    assert groups["1"].support == [2.0]
    assert groups["1"].total == 2
    assert groups["2"].oppose == [1.0]


@pytest.mark.parametrize(
    "line", ["6,1,2", "1,3,2", "1,1,inf", "1,1,-1", "1,1,ABC", "1,1"]
)
def test_rejects_bad_input_without_echoing_values(line: str) -> None:
    with pytest.raises(ValueError) as exc:
        overlap.collect(StringIO(f"pid3,CC24_321c,commonweight\n{line}\n"))
    assert "ABC" not in str(exc.value)


def test_rejects_ambiguous_schema() -> None:
    with pytest.raises(ValueError, match="exactly one"):
        overlap.collect(StringIO("pid3,CC24_321c,commonweight,pid3\n"))


def test_weights_and_suppression() -> None:
    rows = overlap.summarize(
        {
            "1": overlap.PartyAudit(64, [3.0] * 30, [1.0] * 30),
            "2": overlap.PartyAudit(59, [1.0] * 30, [1.0] * 29),
        }
    )
    first, second = rows
    assert first["unweighted_base"] == 60
    assert first["support_pct"] == 75.0
    assert first["oppose_pct"] == 25.0
    assert second == {"party": "Republican", "status": "suppressed"}


def test_wilson_near_boundaries() -> None:
    low, high = overlap.wilson(0.0, 50.0)
    assert low == 0.0 and 0.0 < high < 1.0
    low, high = overlap.wilson(1.0, 50.0)
    assert 0.0 < low < 1.0 and high == 1.0


def test_fails_on_truncated_source() -> None:
    groups = overlap.collect(StringIO("pid3,CC24_321c,commonweight\n1,1,2\n"))
    with pytest.raises(ValueError, match="raw party bases"):
        overlap.verify_counts(groups)


def test_committed_output_contains_aggregates_only() -> None:
    data = json.loads((ROOT / "data/ces-overlap.json").read_text(encoding="utf-8"))
    assert data["field"] == overlap.FIELD
    assert [row["party"] for row in data["parties"]] == list(
        overlap.CATEGORIES.values()
    )
    for row in data["parties"]:
        if row["status"] == "published":
            assert set(row) == {
                "party",
                "status",
                "unweighted_base",
                "support_pct",
                "oppose_pct",
                "support_approx_95_low",
                "support_approx_95_high",
                "oppose_approx_95_low",
                "oppose_approx_95_high",
            }
            assert row["support_pct"] + row["oppose_pct"] == pytest.approx(100)


def test_committed_chart_matches_aggregate() -> None:
    assert render.chart(ROOT / "data/ces-overlap.json") == (
        ROOT / "reports/ces-overlap.svg"
    ).read_text(encoding="utf-8")
