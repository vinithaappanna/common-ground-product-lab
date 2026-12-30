# Cue rubric: questions and acknowledgments

**Status:** a draft for hand review and later code tests. Simple code checks exist for part of it, tested only on invented strings. The rubric has not been applied to real conversations or checked between raters. Every example line was invented for this note.

A cue is something visible in the wording of one turn. It does not show intent, curiosity, listening or how anyone felt. See [what each idea means](constructs.md).

## Cue 1: a question to another participant

**Mark it** when the turn asks the other person for information, a reason or their experience, whether or not it ends with a question mark.

| Invented line | Mark? | Why |
|---|---|---|
| "What led you to that view?" | Yes | Asks for the other person's reasoning. |
| "Tell me what that was like for you." | Yes | A request for experience with no question mark. |
| "How could anyone believe that?" | No | Reads as a challenge, not a request for an answer. |
| "You don't actually read, do you?" | No | A question form carrying an accusation. |
| "I used to ask myself, why bother?" | No | Reports a question, addressed to no one here. |

**Likely false positives** for a question-mark or first-word check: rhetorical questions, loaded questions, quoted questions, "right?" used as emphasis, and question marks inside links.

**Likely misses:** requests phrased as statements, and questions without punctuation.

## Cue 2: an acknowledgment of the other view

**Mark it** when the turn restates or names something specific the other person said, before or without answering it. Agreement is not required.

| Invented line | Mark? | Why |
|---|---|---|
| "So your worry is the cost to small towns. Did I get that right?" | Yes, and also cue 1 | Restates a specific point and checks it. |
| "I see why the waiting time matters to you, though I weigh it differently." | Yes | Names the point while disagreeing. |
| "I hear you, but you're wrong." | No | A stock phrase with nothing specific from the other person. |
| "So you're saying nobody else matters." | No | Restates a claim in a distorted form. Needs the earlier turn to judge. |
| "Great point!" | No | Praise that does not show which point. |

**Likely false positives** for a phrase match on "I hear" or "you're saying": stock openers, sarcasm, negation ("I don't see your point") and distorted restatements.

**Likely misses:** paraphrases that use none of the expected phrases.

## Simple code checks

[`cues.py`](../src/dialogue_lab/cues.py) checks only for a question mark outside links and for a short list of English restating phrases, skipping a phrase negated earlier in the same clause. It does not implement the rules above. The [tests](../tests/test_cues.py) use invented strings and keep examples of false positives and misses visible. Simple negation handling will still get some sentences wrong.

## Marking rules

1. Decide each cue separately: **yes**, **no** or **unsure**. Do not force unsure into yes or no.
2. Judge acknowledgment with the turn it responds to. Without that turn, mark unsure.
3. Count turns, not people. Do not total cues into a participant score.
4. Apply the same rules whatever position a speaker takes.

## Before relying on it

Have two people mark the same invented or properly consented lines without seeing each other's answers, then discuss disagreements and unsure marks. Rewrite a rule that readers apply differently. Wording habits differ across people and settings, so check whether a rule misses some styles of speech more than others.
