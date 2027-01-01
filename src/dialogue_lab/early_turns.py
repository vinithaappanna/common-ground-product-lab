"""Keep later turns, labels and paired conversations out of early-turn tests.

No conversation data is authorized for the lab. This code is exercised only
with invented fixtures. See docs/conversation-cohort-rule.md.
"""

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Turn:
    text: str
    is_attack: bool


@dataclass(frozen=True)
class Conversation:
    conversation_id: str
    pair_id: str | None
    turns: tuple[Turn, ...]  # In reply order, section headers already removed.

    @property
    def derailed(self) -> bool:
        return any(turn.is_attack for turn in self.turns)


@dataclass(frozen=True)
class EarlyView:
    """All a model may see. It has no label, ID, pair or length field."""

    texts: tuple[str, ...]


def early_view(conversation: Conversation, n_turns: int) -> EarlyView | None:
    """Return the first n turns, or None when there is nothing left to forecast.

    A conversation is ineligible if it has no turn after the cut, or if an
    attack already appears within the cut.
    """
    if n_turns < 1:
        raise ValueError("Use at least one early turn.")
    early = conversation.turns[:n_turns]
    if len(conversation.turns) <= n_turns or any(turn.is_attack for turn in early):
        return None
    return EarlyView(tuple(turn.text for turn in early))


def split_keeping_pairs(
    conversations: Sequence[Conversation], held_out_ids: frozenset[str]
) -> tuple[list[Conversation], list[Conversation]]:
    """Return (training, held out), failing if a pair would be divided."""
    by_id = {item.conversation_id: item for item in conversations}
    if len(by_id) != len(conversations):
        raise ValueError("Conversation IDs must be unique.")
    if not held_out_ids <= by_id.keys():
        raise ValueError("A held-out ID is not in the input.")
    for item in conversations:
        if item.pair_id is None:
            continue
        partner = by_id.get(item.pair_id)
        if (
            partner is None
            or partner.pair_id != item.conversation_id
            or partner is item
        ):
            raise ValueError("Each pair must link two supplied conversations.")
        if (item.conversation_id in held_out_ids) != (item.pair_id in held_out_ids):
            raise ValueError("Paired conversations cannot cross the split.")
    return (
        [c for c in conversations if c.conversation_id not in held_out_ids],
        [c for c in conversations if c.conversation_id in held_out_ids],
    )
