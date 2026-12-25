"""Draw estimated and self-reported spread for both guessing directions."""

from __future__ import annotations

import argparse
import json
from decimal import Decimal
from pathlib import Path

from dialogue_lab.perception import (
    Aggregate,
    ComparisonKey,
    ResponseScale,
    checked_values,
)

AXIS_MAX = 3  # One fixed axis, starting at zero, for every bar.
LEFT = 40
PIXELS_PER_POINT = 220


def rows(source: Path) -> list[tuple[str, str, Decimal, Decimal]]:
    """Return (observer, target, estimated, self-reported) after the pair check."""
    data = json.loads(source.read_text(encoding="utf-8"))
    raw = data["scale"]
    scale = ResponseScale(
        raw["wording_id"],
        tuple(raw["points"]),
        raw["low_anchor"],
        raw["high_anchor"],
    )
    result = []
    for item in data["comparisons"]:
        key = ComparisonKey(
            data["release"],
            data["study"],
            data["issue"],
            item["observer"],
            item["target"],
        )
        estimated, reported = checked_values(
            Aggregate(key, scale, data["measure"], Decimal(item["estimated"])),
            Aggregate(key, scale, data["measure"], Decimal(item["self_reported"])),
        )
        if max(estimated, reported) > AXIS_MAX:
            raise ValueError("A value falls outside the chart axis.")
        result.append((item["observer"], item["target"], estimated, reported))
    return result


def _text(x: float, y: float, content: str, size: int = 14, extra: str = "") -> str:
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}"{extra}>{content}</text>'


def alt_text(pairs: list[tuple[str, str, Decimal, Decimal]]) -> str:
    """Describe the chart for someone who cannot see it.

    Each sentence names who guessed and whose own answers were measured.
    """
    comparisons = " ".join(
        f"{observer} guessed how spread out the views of {target} were: {estimated}. "
        f"The spread measured from the answers of {target} was {reported}."
        for observer, target, estimated, reported in pairs
    )
    return (
        "Bar chart for one 2022 gun control item answered on a 0 to 10 scale. "
        "Spread is the standard deviation in scale points, shown on a 0 to 3 axis. "
        f"{comparisons} "
        "These are group summaries, not answer distributions or overlap."
    )


def chart(source: Path) -> str:
    muted = ' fill="#466070"'
    bold = ' font-weight="700"'
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 520" role="img" '
        'aria-labelledby="title description">',
        '<title id="title">Estimated and self-reported spread of views on one '
        "2022 gun control item</title>",
    ]
    pairs = rows(source)
    description = alt_text(pairs)
    parts.extend(
        (
            f'<desc id="description">{description}</desc>',
            '<rect width="760" height="520" rx="18" fill="#fbfcfd"/>',
            '<g font-family="system-ui,Arial,sans-serif" fill="#142b38">',
            _text(LEFT, 46, "How spread out were the other party's views?", 24, bold),
            _text(LEFT, 72, "One 2022 gun control item, answered on a 0 to 10 scale"),
            _text(
                LEFT,
                94,
                "Spread is the standard deviation (SD) in scale points. "
                "A longer bar means more varied answers.",
                13,
                muted,
            ),
        )
    )
    for tick in range(AXIS_MAX + 1):
        x = LEFT + PIXELS_PER_POINT * tick
        parts.append(_text(x, 418, str(tick), 13, muted + ' text-anchor="middle"'))
    for index, (observer, target, estimated, reported) in enumerate(pairs):
        top = 134 + 138 * index
        parts.append(
            _text(LEFT + 8, top, f"{observer} guessing about {target}", 17, bold)
        )
        bars = (
            (
                f"Estimated by {observer} (average spread across each person's guesses)",
                estimated,
                'fill="#fbfcfd" stroke="#17635d" stroke-width="2" stroke-dasharray="7 4"',
            ),
            (
                f"Self-reported by {target} (their own answers)",
                reported,
                'fill="#17635d"',
            ),
        )
        for offset, (label, value, style) in enumerate(bars):
            y = top + 14 + 50 * offset
            width = float(value * PIXELS_PER_POINT)
            parts.append(_text(LEFT + 8, y + 10, label, 13))
            # Grid segments sit beside the bars only, so they never cross a label.
            for tick in range(AXIS_MAX + 1):
                x = LEFT + PIXELS_PER_POINT * tick
                parts.append(
                    f'<line x1="{x}" x2="{x}" y1="{y + 14}" y2="{y + 40}" '
                    'stroke="#cbd9df"/>'
                )
            parts.append(
                f'<rect x="{LEFT}" y="{y + 16}" width="{width:g}" height="22" {style}/>'
            )
            parts.append(_text(LEFT + width + 8, y + 32, f"{value}", 15, bold))
    parts.extend(
        (
            _text(
                LEFT,
                446,
                "Study 1 (Dias, Lelkes and Pearl): U.S. online panel, June 27 to July 8, 2022.",
                12,
                muted,
            ),
            _text(
                LEFT,
                464,
                "2,069 respondents across three issues. Party-by-issue bases and uncertainty are not in the source table.",
                12,
                muted,
            ),
            _text(
                LEFT,
                482,
                "These bars do not show answer distributions or overlap.",
                12,
                muted,
            ),
            _text(
                LEFT,
                500,
                "Public aggregates: Harvard Dataverse 10.7910/DVN/RX37FT V3.0, CC0 1.0.",
                12,
                muted,
            ),
            "</g></svg>",
        )
    )
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path, default=Path("data/perception-study1-spread.json")
    )
    parser.add_argument(
        "--output", type=Path, default=Path("reports/perception-spread.svg")
    )
    args = parser.parse_args()
    args.output.write_text(chart(args.input), encoding="utf-8")


if __name__ == "__main__":
    main()
