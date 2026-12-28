# Politeness, accusation and constructive dialogue are different things

A label in a research dataset is a **proxy**: something that was actually marked. A **construct** is what a product hopes to learn about. This note keeps them apart before any cue work starts. No corpus text was downloaded or used.

| | Politeness annotation | Accusation (personal attack label) | Constructive dialogue |
|---|---|---|---|
| What it is | Annotators' ratings of how polite a request reads | Annotators' judgment that a comment contains a personal attack | A product goal: people can take part, explain their view and engage with a different one |
| Where it comes from | [Politeness paper][politeness]: five ratings per request, adjusted for each annotator and averaged | [Conversations Gone Awry][awry]: comments judged by three crowdsourced annotators | The lab's own working definition, not yet validated |
| Unit | One request | One comment, also rolled up to the whole conversation | A person's experience of a whole session |
| What it can miss | Whether anyone listened, or whether a polite line carried a hostile point | Contempt or dismissal that isn't a direct attack; anything said later, if only the opening is read | Needs participant reports and observed behavior; one text label cannot supply it |

"Accusation" is the lab's shorthand here. The dataset's label is **personal attack**, which is narrower: someone can accuse another of being wrong, or of missing evidence, without attacking them.

## Invented examples

These lines were written for this note. They are not data, were not annotated and only show why the three ideas can disagree.

| Invented line | How it could read |
|---|---|
| "Would you kindly stop pretending you care about facts?" | Polite wording around an accusation of bad faith. |
| "No. That number is from a different year." | Blunt, not an attack, and possibly useful to the conversation. |
| "Thanks for sharing. Anyway, as I was saying." | Courteous, with no sign the speaker took in the reply. |

## Rules for later work

1. Name a feature after what it detects, for example "contains a question mark", not "curious".
2. A politeness score is not a safety score, and the absence of an attack label is not evidence of constructive dialogue.
3. A cue seen before a problem is an association. It does not show that teaching the cue prevents the problem.
4. Online talk-page results do not establish what happens in a facilitated live conversation.
5. The proposed [outcome measure](metrics.md) asks participants whether they felt safe and heard. It also needs testing before use.

Both datasets remain **not cleared** for ingestion. See the [source register](../data/sources.md) and the [workshop source review](workshop-source-review.md).

[politeness]: https://arxiv.org/abs/1306.6078
[awry]: https://convokit.cornell.edu/documentation/awry.html
