"""The draft cards must treat both parties alike and match the report."""

import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
DRAFT = (ROOT / "docs" / "perception-feedback-screen.md").read_text("utf-8")
REPORT = (ROOT / "reports" / "perception-gaps.md").read_text("utf-8")


def card(group: str) -> str:
    match = re.search(rf"### Card: {group}\n\n((?:>.*\n)+?)\n", DRAFT)
    assert match is not None
    return match.group(1)


def test_cards_differ_only_by_group_and_numbers() -> None:
    def template(group: str) -> str:
        return re.sub(r"\d+\.\d+", "N", card(group).replace(group, "GROUP"))

    assert template("Democrats") == template("Republicans")


def test_card_numbers_match_the_self_reported_columns() -> None:
    for group in ("Democrats", "Republicans"):
        row = re.search(rf"^\| \w+ \| {group} \|.*$", REPORT, re.MULTILINE)
        assert row is not None
        cells = [cell.strip() for cell in row.group().strip("|").split("|")]
        # Columns 3 and 5 hold the group's own mean and spread.
        assert re.findall(r"\d+\.\d+", card(group)) == [cells[3], cells[5]]
