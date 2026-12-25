"""The spread chart must match its source values and use one scale."""

import json
import re
from decimal import Decimal
from pathlib import Path

import pytest

from dialogue_lab.spread_chart import alt_text, chart, rows

ROOT = Path(__file__).parents[1]
SOURCE = ROOT / "data" / "perception-study1-spread.json"


def test_committed_chart_is_current() -> None:
    committed = (ROOT / "reports" / "perception-spread.svg").read_text("utf-8")
    assert committed == chart(SOURCE)


def test_every_bar_uses_the_same_pixels_per_scale_point() -> None:
    values = [value for _, _, *pair in rows(SOURCE) for value in pair]
    widths = [
        Decimal(width)
        for width in re.findall(r'width="([\d.]+)" height="22"', chart(SOURCE))
    ]
    assert widths == [value * 220 for value in values]


def test_chart_values_match_the_report_table() -> None:
    report = (ROOT / "reports" / "perception-gaps.md").read_text("utf-8")
    for observer, target, estimated, reported in rows(SOURCE):
        row = re.search(rf"^\| {observer} \| {target} \|.*$", report, re.MULTILINE)
        assert row is not None
        cells = [cell.strip() for cell in row.group().strip("|").split("|")]
        assert cells[4:6] == [str(estimated), str(reported)]


def test_alt_text_says_who_guessed_and_who_was_measured() -> None:
    text = alt_text(rows(SOURCE))
    for observer, target, estimated, reported in rows(SOURCE):
        assert (
            f"{observer} guessed how spread out the views of {target} were: "
            f"{estimated}. The spread measured from the answers of {target} "
            f"was {reported}."
        ) in text


def test_report_and_svg_carry_the_same_alt_text() -> None:
    text = alt_text(rows(SOURCE))
    report = (ROOT / "reports" / "perception-gaps.md").read_text("utf-8")
    assert f"![{text}](perception-spread.svg)" in report
    assert f'<desc id="description">{text}</desc>' in chart(SOURCE)


def test_value_beyond_the_axis_is_rejected(tmp_path: Path) -> None:
    data = json.loads(SOURCE.read_text("utf-8"))
    data["comparisons"][0]["self_reported"] = "3.01"
    changed = tmp_path / "test-only.json"
    changed.write_text(json.dumps(data), "utf-8")
    with pytest.raises(ValueError, match="outside the chart axis"):
        rows(changed)
