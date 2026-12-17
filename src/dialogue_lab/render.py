"""Generate a static, color-independent chart from the published aggregate."""

from __future__ import annotations

import argparse
import json
from html import escape
from pathlib import Path
from typing import TypedDict, cast


class PartyRow(TypedDict):
    party: str
    status: str
    support_pct: float
    oppose_pct: float


def chart(source: Path) -> str:
    data = json.loads(source.read_text(encoding="utf-8"))
    parties = cast(list[PartyRow], data["parties"])
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 520" role="img" '
        'aria-labelledby="title description">',
        '<title id="title">Views on requiring criminal background checks on all gun sales</title>',
        '<desc id="description">Two-option weighted shares by self-reported party. '
        "Exact numbers and uncertainty are in the accompanying table.</desc>",
        '<rect width="860" height="520" rx="18" fill="#fbfcfd"/>',
        '<g font-family="system-ui,Arial,sans-serif" fill="#142b38">',
        '<text x="38" y="56" font-size="27" font-weight="700">Background checks on all gun sales</text>',
        '<text x="38" y="87" font-size="16">Support and opposition by self-reported party</text>',
        '<text x="38" y="112" font-size="14" fill="#466070">2024 Cooperative Election Study · pre-election wave</text>',
        '<rect x="38" y="136" width="14" height="14" rx="2" fill="#17635d"/>',
        '<text x="59" y="148" font-size="14">Support</text>',
        '<rect x="144" y="136" width="14" height="14" rx="2" fill="#ebc782"/>',
        '<text x="165" y="148" font-size="14">Oppose</text>',
        '<text x="783" y="149" text-anchor="end" font-size="13" fill="#466070">Support / Oppose</text>',
    ]
    for pct in (0, 25, 50, 75, 100):
        x = 174 + 4.8 * pct
        parts.extend(
            (
                f'<line x1="{x:g}" x2="{x:g}" y1="181" y2="425" stroke="#cbd9df"/>',
                f'<text x="{x:g}" y="448" text-anchor="middle" font-size="13" fill="#466070">{pct}%</text>',
            )
        )
    for index, row in enumerate(parties):
        y = 190 + 46 * index
        parts.append(
            f'<text x="38" y="{y + 19}" font-size="15">{escape(row["party"])}</text>'
        )
        if row["status"] != "published":
            parts.append(
                f'<text x="181" y="{y + 19}" font-size="14">Withheld: small cell</text>'
            )
            continue
        support, oppose = row["support_pct"], row["oppose_pct"]
        split = 4.8 * support
        parts.extend(
            (
                f'<rect x="174" y="{y}" width="480" height="26" fill="#ebc782"/>',
                f'<rect x="174" y="{y}" width="{split:.2f}" height="26" fill="#17635d"/>',
                f'<text x="783" y="{y + 18}" text-anchor="end" font-size="15" font-weight="600">'
                f"{support:.1f}% / {oppose:.1f}%</text>",
            )
        )
    parts.extend(
        (
            '<text x="38" y="486" font-size="13" fill="#466070">Weighted shares among respondents who answered; see table for bases and approximate intervals.</text>',
            "</g></svg>",
        )
    )
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/ces-overlap.json"))
    parser.add_argument("--output", type=Path, default=Path("reports/ces-overlap.svg"))
    args = parser.parse_args()
    args.output.write_text(chart(args.input), encoding="utf-8")


if __name__ == "__main__":
    main()
