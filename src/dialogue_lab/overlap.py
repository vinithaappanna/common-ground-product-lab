"""Reproduce one disclosure-safe CES issue table without storing survey records."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import TextIO

SOURCE_URL = "https://dataverse.harvard.edu/api/access/datafile/12050325"
SOURCE_PAGE = "https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi%3A10.7910%2FDVN%2FX11EP6&version=9.0"
SOURCE_MD5 = "b740b9305fee50e1a34656b513f55c57"  # Publisher integrity checksum.
SOURCE_SIZE = 183_679_005
FIELD = "CC24_321c"
CATEGORIES = {
    "1": "Democrat",
    "2": "Republican",
    "3": "Independent",
    "4": "Other",
    "5": "Not sure",
}
RESPONSES = {"1": "Support", "2": "Oppose"}
EXPECTED_GROUPS = {"1": 22982, "2": 15913, "3": 16292, "4": 2371, "5": 2442}
EXPECTED_RESPONSES = {"1": 56085, "2": 3912}
MIN_CELL = 30
QUESTION_STEM = "On the issue of gun regulation, do you support or oppose a proposal that would do the following?"
QUESTION = "Require criminal background checks on all gun sales"


@dataclass
class PartyAudit:
    total: int = 0
    support: list[float] = field(default_factory=list)
    oppose: list[float] = field(default_factory=list)


def collect(source: TextIO) -> dict[str, PartyAudit]:
    reader = csv.reader(source)
    header = next(reader, [])
    required = ("pid3", FIELD, "commonweight")
    if any(header.count(name) != 1 for name in required):
        raise ValueError("Source does not have exactly one of each required column.")
    pidx, ridx, widx = (header.index(name) for name in required)
    groups = {code: PartyAudit() for code in CATEGORIES}
    for row in reader:
        if len(row) != len(header):
            raise ValueError("Source row does not match the declared schema.")
        group, response, raw_weight = row[pidx], row[ridx], row[widx]
        if group not in groups:
            raise ValueError("Unexpected party category.")
        groups[group].total += 1
        try:
            weight = float(raw_weight)
        except ValueError:
            raise ValueError("A survey weight could not be parsed.") from None
        if not math.isfinite(weight) or weight <= 0:
            raise ValueError("Weights must be finite and positive.")
        if response in {"", "NA"}:
            continue
        if response not in RESPONSES:
            raise ValueError("Unexpected issue response category.")
        target = groups[group].support if response == "1" else groups[group].oppose
        target.append(weight)
    return groups


def verify_counts(groups: dict[str, PartyAudit]) -> None:
    if {group: audit.total for group, audit in groups.items()} != EXPECTED_GROUPS:
        raise ValueError("The raw party bases do not match the source guide.")
    counts = {
        "1": sum(len(audit.support) for audit in groups.values()),
        "2": sum(len(audit.oppose) for audit in groups.values()),
    }
    if counts != EXPECTED_RESPONSES:
        raise ValueError("The raw issue counts do not match the source guide.")


def wilson(p: float, n_eff: float) -> tuple[float, float]:
    z = 1.959963984540054
    center = p + z * z / (2 * n_eff)
    half = z * math.sqrt(p * (1 - p) / n_eff + z * z / (4 * n_eff**2))
    factor = 1 + z * z / n_eff
    lower = 0.0 if p == 0.0 else max(0.0, (center - half) / factor)
    upper = 1.0 if p == 1.0 else min(1.0, (center + half) / factor)
    return lower, upper


def summarize(groups: dict[str, PartyAudit]) -> list[dict[str, object]]:
    output: list[dict[str, object]] = []
    for code, group in groups.items():
        name = CATEGORIES[code]
        if min(len(group.support), len(group.oppose)) < MIN_CELL:
            output.append({"party": name, "status": "suppressed"})
            continue
        weights = group.support + group.oppose
        weight_total = math.fsum(weights)
        p = math.fsum(group.support) / weight_total
        n_eff = weight_total**2 / math.fsum(w * w for w in weights)
        lo, hi = wilson(p, n_eff)
        output.append(
            {
                "party": name,
                "status": "published",
                "unweighted_base": len(weights),
                "support_pct": round(p * 100, 1),
                "oppose_pct": round((1 - p) * 100, 1),
                "support_approx_95_low": round(lo * 100, 1),
                "support_approx_95_high": round(hi * 100, 1),
                "oppose_approx_95_low": round((1 - hi) * 100, 1),
                "oppose_approx_95_high": round((1 - lo) * 100, 1),
            }
        )
    return output


def fetch() -> dict[str, PartyAudit]:
    # Anonymous temporary file; raw survey bytes are removed on close, even on error.
    # Only the three allowlisted columns are used; errors never echo respondent values.
    with tempfile.TemporaryFile() as raw:
        subprocess.run(
            [
                "curl",
                "--fail",
                "--silent",
                "--show-error",
                "--location",
                "--proto",
                "=https",
                "--proto-redir",
                "=https",
                "--max-time",
                "90",
                "--max-filesize",
                str(SOURCE_SIZE),
                SOURCE_URL,
            ],
            stdout=raw,
            check=True,
        )
        if raw.tell() != SOURCE_SIZE:
            raise ValueError("Source does not match the pinned file size.")
        raw.seek(0)
        checksum = hashlib.file_digest(raw, "md5").hexdigest()
        if checksum != SOURCE_MD5:
            raise ValueError("Source does not match the publisher's pinned checksum.")
        raw.seek(0)
        with io.TextIOWrapper(raw, encoding="utf-8-sig", newline="") as text:
            return collect(text)


def rebuild(output: Path) -> None:
    groups = fetch()
    verify_counts(groups)
    result = {
        "source": SOURCE_PAGE,
        "release": "9.0",
        "source_file_id": 12050325,
        "field": FIELD,
        "weight": "commonweight",
        "wave": "2024 pre-election",
        "question_stem": QUESTION_STEM,
        "question": QUESTION,
        "parties": summarize(groups),
    }
    content = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", dir=output.parent, encoding="utf-8", delete=False
    ) as tmp:
        staged = Path(tmp.name)
        try:
            tmp.write(content)
            tmp.flush()
            staged.replace(output)
        finally:
            staged.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/ces-overlap.json"))
    args = parser.parse_args()
    rebuild(args.output)


if __name__ == "__main__":
    main()
