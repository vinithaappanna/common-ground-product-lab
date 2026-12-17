"""Refresh the reviewed aggregate and chart, logging only substantive diffs."""

from __future__ import annotations

import argparse
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from dialogue_lab.overlap import rebuild
from dialogue_lab.render import chart

ARTIFACTS = ("data/ces-overlap.json", "reports/ces-overlap.svg")
CHANGELOG = "reports/data-changelog.md"


def refresh(root: Path, *, as_of: str) -> tuple[str, ...]:
    """Validate and stage every output before touching reviewed repository files."""
    with TemporaryDirectory(prefix=".refresh-", dir=root) as temp:
        staging = Path(temp)
        for relative in (*ARTIFACTS, CHANGELOG):
            (staging / relative).parent.mkdir(parents=True, exist_ok=True)
        staged_data, staged_chart = (staging / name for name in ARTIFACTS)
        rebuild(staged_data)
        staged_chart.write_text(chart(staged_data), encoding="utf-8")
        changed = tuple(
            name
            for name in ARTIFACTS
            if not (root / name).exists()
            or (root / name).read_bytes() != (staging / name).read_bytes()
        )
        if not changed:
            return ()
        log = root / CHANGELOG
        old = log.read_text(encoding="utf-8") if log.exists() else "# Data changelog\n"
        label = ", ".join(f"`{name}`" for name in changed)
        (staging / CHANGELOG).write_text(
            f"{old.rstrip()}\n\n- {as_of} (UTC): Regenerated {label} from the validated CES release.\n",
            encoding="utf-8",
        )
        for name in (*changed, CHANGELOG):
            (staging / name).replace(root / name)
        return changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    changed = refresh(args.root, as_of=datetime.now(UTC).date().isoformat())
    print(
        f"Updated: {', '.join(changed)}" if changed else "No substantive output change."
    )


if __name__ == "__main__":
    main()
