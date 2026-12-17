"""Refresh writes are gated on verified inputs and actual output changes."""

from pathlib import Path

import pytest

from dialogue_lab import refresh

BASE = Path(__file__).resolve().parents[1]


def seed(root: Path) -> None:
    for relative in (*refresh.ARTIFACTS, refresh.CHANGELOG):
        dest = root / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((BASE / relative).read_bytes())


def supply_current(path: Path) -> None:
    path.write_bytes((BASE / refresh.ARTIFACTS[0]).read_bytes())


def test_identical_run_does_not_touch_outputs_or_changelog(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seed(tmp_path)
    monkeypatch.setattr(refresh, "rebuild", supply_current)
    original = {
        name: (tmp_path / name).stat().st_mtime_ns
        for name in (*refresh.ARTIFACTS, refresh.CHANGELOG)
    }
    assert refresh.refresh(tmp_path, as_of="2099-01-01") == ()
    assert original == {name: (tmp_path / name).stat().st_mtime_ns for name in original}


def test_changes_log_only_changed_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seed(tmp_path)
    monkeypatch.setattr(refresh, "rebuild", supply_current)
    artifact = refresh.ARTIFACTS[1]
    (tmp_path / artifact).write_text("old chart", encoding="utf-8")
    assert refresh.refresh(tmp_path, as_of="2099-01-02") == (artifact,)
    log = (tmp_path / refresh.CHANGELOG).read_text(encoding="utf-8")
    assert "2099-01-02" in log and f"`{artifact}`" in log
    assert refresh.refresh(tmp_path, as_of="2099-01-03") == ()
    assert (tmp_path / refresh.CHANGELOG).read_text(encoding="utf-8") == log


def test_unverified_source_never_replaces_published_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seed(tmp_path)
    original = {
        name: (tmp_path / name).read_bytes()
        for name in (*refresh.ARTIFACTS, refresh.CHANGELOG)
    }

    def broken(_: Path) -> None:
        raise ValueError("source mismatch")

    monkeypatch.setattr(refresh, "rebuild", broken)
    with pytest.raises(ValueError, match="source mismatch"):
        refresh.refresh(tmp_path, as_of="2099-01-01")
    assert original == {name: (tmp_path / name).read_bytes() for name in original}
