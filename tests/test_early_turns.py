"""Leakage checks. Every conversation here is an invented test fixture."""

from dataclasses import fields, replace

import pytest

from dialogue_lab.early_turns import (
    Conversation,
    EarlyView,
    Turn,
    early_view,
    split_keeping_pairs,
)


def talk(cid: str, pair: str | None, *attacks: bool) -> Conversation:
    turns = tuple(Turn(f"fixture turn {i}", flag) for i, flag in enumerate(attacks))
    return Conversation(cid, pair, turns)


CALM = talk("fixture-a", "fixture-b", False, False, False)
LATER_ATTACK = talk("fixture-b", "fixture-a", False, False, True)
OTHER = talk("fixture-c", None, False, False, False)


def test_view_exposes_only_text() -> None:
    assert [field.name for field in fields(EarlyView)] == ["texts"]


def test_changing_the_future_or_label_cannot_change_the_view() -> None:
    changed = replace(
        LATER_ATTACK,
        turns=LATER_ATTACK.turns[:2]
        + (Turn("different later text", False), Turn("one more", False)),
    )
    assert LATER_ATTACK.derailed and not changed.derailed
    assert early_view(LATER_ATTACK, 2) == early_view(changed, 2)
    assert early_view(LATER_ATTACK, 2) == EarlyView(
        ("fixture turn 0", "fixture turn 1")
    )


@pytest.mark.parametrize(
    "conversation, n_turns",
    [
        (talk("fixture-d", None, False, True, False), 2),  # attack inside the cut
        (talk("fixture-e", None, False, False), 2),  # nothing left to forecast
    ],
)
def test_ineligible_conversations_give_no_view(
    conversation: Conversation, n_turns: int
) -> None:
    assert early_view(conversation, n_turns) is None


def test_zero_turns_is_an_error() -> None:
    with pytest.raises(ValueError, match="at least one"):
        early_view(CALM, 0)


def test_pair_stays_on_one_side() -> None:
    train, held = split_keeping_pairs(
        [CALM, LATER_ATTACK, OTHER], frozenset({"fixture-a", "fixture-b"})
    )
    assert train == [OTHER]
    assert held == [CALM, LATER_ATTACK]


@pytest.mark.parametrize("held", [{"fixture-a"}, {"fixture-b"}])
def test_divided_pair_is_rejected(held: set[str]) -> None:
    with pytest.raises(ValueError, match="cannot cross"):
        split_keeping_pairs([CALM, LATER_ATTACK, OTHER], frozenset(held))


@pytest.mark.parametrize(
    "conversations",
    [
        [CALM, OTHER],  # partner missing
        [CALM, replace(LATER_ATTACK, pair_id=None)],  # one-way link
        [replace(CALM, pair_id="fixture-a")],  # paired with itself
    ],
)
def test_broken_pair_links_are_rejected(conversations: list[Conversation]) -> None:
    with pytest.raises(ValueError, match="must link"):
        split_keeping_pairs(conversations, frozenset())
