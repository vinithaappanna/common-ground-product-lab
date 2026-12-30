"""Every string here is an invented test fixture, not data from any person."""

import pytest

from dialogue_lab.cues import has_question_mark, has_restating_phrase


@pytest.mark.parametrize(
    "fixture, expected",
    [
        ("What led you to that view?", True),
        ("Why?!", True),
        ("Read https://example.test/page?id=1 first.", False),
        ("Did you read https://example.test/page?", True),
        ("Full width\uff1f", True),
        ("\u0644\u0645\u0627\u0630\u0627\u061f", True),
        ("Wait\u203d", True),
        ("", False),
    ],
)
def test_question_mark(fixture: str, expected: bool) -> None:
    assert has_question_mark(fixture) is expected


@pytest.mark.parametrize(
    "fixture, expected",
    [
        ("I see why the wait matters to you.", True),
        ("SO YOU\u2019RE SAYING the cost is the problem?", True),
        ("I don't see why that matters.", False),
        ("I don\u2019t see your point.", False),
        ("It's not that I see your point.", False),
        ("I can't say I understand why.", False),
        ("I don't agree, but I see why you would.", True),
        ("No. I see your point.", True),
    ],
)
def test_restating_phrase_and_negation(fixture: str, expected: bool) -> None:
    assert has_restating_phrase(fixture) is expected


# The next two tests record known errors so nobody reads a match as the cue.
@pytest.mark.parametrize(
    "fixture, check",
    [
        ("How could anyone believe that?", has_question_mark),
        ("I hear you, but you're wrong.", has_restating_phrase),
        ("I see your point? Not a chance.", has_restating_phrase),
    ],
)
def test_known_false_positives(fixture, check) -> None:  # type: ignore[no-untyped-def]
    assert check(fixture)


@pytest.mark.parametrize(
    "fixture, check",
    [
        ("Tell me what that was like for you.", has_question_mark),
        ("The cost to small towns is what worries you.", has_restating_phrase),
    ],
)
def test_known_misses(fixture, check) -> None:  # type: ignore[no-untyped-def]
    assert not check(fixture)
