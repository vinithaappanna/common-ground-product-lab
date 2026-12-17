"""Interactive companion to the CES issue report; input is the reviewed aggregate only."""

from __future__ import annotations

import json
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    st.set_page_config(page_title="Common Ground Product Lab", layout="centered")
    st.caption("COMMON GROUND PRODUCT LAB  /  ISSUE OVERLAP")
    st.title("Where do views overlap?")
    st.write(
        "Explore one question from the 2024 pre-election Cooperative Election Study."
    )
    data = json.loads((ROOT / "data/ces-overlap.json").read_text(encoding="utf-8"))
    st.subheader(data["question"])
    st.caption(data["question_stem"])

    published = {
        row["party"]: row for row in data["parties"] if row["status"] == "published"
    }
    labels = list(published)
    selected = st.multiselect("Compare party-ID groups", labels, default=labels)
    answer = st.radio(
        "Show in chart", ["Both responses", "Support", "Oppose"], horizontal=True
    )
    if not selected:
        st.info("Choose at least one group to compare.")
    elif published:
        ordered = [label for label in labels if label in selected]
        chart_rows = [
            {
                "Party": label,
                "Answer": response,
                "Share": published[label][f"{response.lower()}_pct"],
            }
            for label in ordered
            for response in ("Support", "Oppose")
            if answer in {"Both responses", response}
        ]
        st.vega_lite_chart(
            spec={
                "data": {"values": chart_rows},
                "description": "Weighted percentages by self-reported party. Exact values are in the table.",
                "mark": {"type": "bar", "cornerRadiusEnd": 2},
                "height": {"step": 35},
                "encoding": {
                    "x": {
                        "field": "Share",
                        "type": "quantitative",
                        "scale": {"domain": [0, 100]},
                        "axis": {"title": "Weighted share (%)", "tickCount": 5},
                    },
                    "y": {
                        "field": "Party",
                        "type": "nominal",
                        "title": None,
                        "sort": ordered,
                    },
                    "color": {
                        "field": "Answer",
                        "type": "nominal",
                        "scale": {
                            "domain": ["Support", "Oppose"],
                            "range": ["#17635d", "#b57a24"],
                        },
                        "legend": {
                            "title": None,
                            "orient": "top",
                            "direction": "horizontal",
                        },
                    },
                    "order": {"field": "Answer", "sort": "descending"},
                    "tooltip": [
                        {"field": "Party", "type": "nominal"},
                        {"field": "Answer", "type": "nominal"},
                        {
                            "field": "Share",
                            "type": "quantitative",
                            "title": "Weighted %",
                            "format": ".1f",
                        },
                    ],
                },
            },
            width="stretch",
        )
        st.subheader("Exact values")
        st.caption(
            "The table always shows both responses and an approximate 95% interval for each."
        )
        table = [
            "| Party | Base | Support (approx. interval) | Oppose (approx. interval) |",
            "|---|---:|---:|---:|",
        ]
        for label in ordered:
            row = published[label]
            table.append(
                f"| {label} | {row['unweighted_base']:,} | "
                f"{row['support_pct']:.1f}% ({row['support_approx_95_low']:.1f}–{row['support_approx_95_high']:.1f}%) | "
                f"{row['oppose_pct']:.1f}% ({row['oppose_approx_95_low']:.1f}–{row['oppose_approx_95_high']:.1f}%) |"
            )
        st.markdown("\n".join(table))

    st.divider()
    st.subheader("Use this as a starting point")
    st.write(
        "This is one historical survey item, not a current poll. Similar answers may reflect different reasons. "
        "Intervals account for uneven survey weights approximately; they do not capture all sources of uncertainty."
    )
    withheld = [row["party"] for row in data["parties"] if row["status"] != "published"]
    if withheld:
        st.caption(f"Withheld because of small response cells: {', '.join(withheld)}.")
    st.link_button("Open CES source and codebook", data["source"])


if __name__ == "__main__":
    main()
