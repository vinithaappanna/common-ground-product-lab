# Coarse conversation cohort rule

**Status:** a plan only. No conversation data is authorized or in the lab. Meeting this plan would not by itself permit any dataset. See the [source register](../data/sources.md).

A **cohort** here is the set of whole conversations that one aggregate result describes.

## Gate before any record is opened

All must be recorded first:

1. Written reuse rights for the exact package and version, including its underlying text.
2. An approved privacy review and purpose.
3. A named place to process the data outside this repository, with access limits and a deletion date.

If any is missing, stop.

## Exclude

- Private, deleted or access-restricted messages.
- Conversations where the source or a participant has withdrawn permission.
- Conversations involving known minors, or centered on health or another sensitive trait.
- Conversations without a usable reply order, or without the turns the question needs.
- Section headers and automated messages, which are not turns by a participant.

## Transform before analysis

| Field | Rule |
|---|---|
| Names, account IDs, links, email addresses, phone numbers | Remove. Do not replace names with a stable code across datasets. |
| Message text | Use only inside the approved processing location. It never enters the repository, logs or reports. |
| Exact times | Replace with reply order. Keep no dates finer than year. |
| Page or thread titles and IDs | Remove from outputs. |
| Speaker traits | Do not infer politics, demographics or location. |

Removing names does not make conversation text anonymous. The transformed records stay restricted.

## Define the cohort

- Choose by rules fixed before seeing outcomes. Record how many conversations each rule removed.
- Keep a whole conversation together. Keep paired conversations together.
- Group only coarsely, for example by source and year. Do not group by person or by a small community.
- Do not combine sources into one cohort.

## Early-turn evaluation

[`early_turns.py`](../src/dialogue_lab/early_turns.py) gives a model only the text of the first turns. A conversation is left out if an attack already appears in those turns or nothing follows them. Paired conversations must fall on the same side of a split. The [tests](../tests/test_early_turns.py) use invented fixtures. They do not catch leaks inside the text itself, such as a quoted later reply or a moderator's note added afterward, or the same speaker appearing on both sides.

## What may leave

Counts and shares for groups of at least 30 conversations, with no text. Withhold smaller groups, and any total that would reveal a withheld group. The threshold of 30 matches the lab's current table rule. It is a project choice, not a guarantee that no one can be identified.
