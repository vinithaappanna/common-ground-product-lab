"""Detect two surface features of one English turn.

These are wording checks, not measures of curiosity or listening. See
docs/cue-rubric.md for what they miss. Do not total them into a person's score.
"""

import re
import unicodedata

# Keeps punctuation that follows a link, so "did you read <link>?" still counts.
_LINK = re.compile(r"(?:https?://|www\.)\S+?(?=[?!.,;:)\u061f]*(?:\s|$))")
_QUESTION_MARKS = ("?", "\u061f", "\u203d")  # ASCII, Arabic, interrobang
_RESTATING = re.compile(
    r"\b(?:i see (?:why|your point)|i understand why|i hear you"
    r"|so you're saying|so your (?:worry|concern|point) is)\b"
)
_NEGATOR = re.compile(r"\b(?:no|not|never|cannot|hardly)\b|n't\b")
_CLAUSE_BREAK = re.compile(r"[.!?;,:]|\bbut\b")


def _normalise(turn: str) -> str:
    # NFKC folds full-width forms; curly apostrophes need their own step.
    text = unicodedata.normalize("NFKC", turn).replace("\u2019", "'")
    return _LINK.sub("", text.casefold())


def has_question_mark(turn: str) -> bool:
    """True if a question mark appears outside a link."""
    text = _normalise(turn)
    return any(mark in text for mark in _QUESTION_MARKS)


def has_restating_phrase(turn: str) -> bool:
    """True if a listed phrase appears with no negation earlier in its clause."""
    text = _normalise(turn)
    return any(
        not _NEGATOR.search(_CLAUSE_BREAK.split(text[: match.start()])[-1])
        for match in _RESTATING.finditer(text)
    )
