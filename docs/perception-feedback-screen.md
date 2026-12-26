# Draft: a perception feedback screen

**Status:** a paper draft for testing. It is not built, has not been shown to readers and is not the study's survey wording. It does not show that feedback improves dialogue.

**Goal:** let a reader check a guess about one group's answers, with an easy way out and the same treatment for both parties.

## Screen 1: invitation

> **Want to try a guess?**
> See how people in one 2022 survey answered a question about gun control. It takes one guess, and you can skip it.
> We don't ask which party you belong to, and this draft saves nothing.
>
> [ Try it ]   [ No thanks ]

"No thanks" returns the reader to what they were doing. No reminder, penalty or locked content follows. A Skip button stays on every later screen.

## Screen 2: one guess

> **Where do you think the average answer fell among [Democrats / Republicans] in the survey?**
> 0: the Second Amendment should be repealed or does not apply to citizens, and guns should be outlawed
> 10: it protects the right to arms and guns should not be regulated
>
> [ 0 to 10 slider, with no starting value ]
> [ Show the survey answer ]   [ Show it without guessing ]   [ Skip ]

The reader chooses which group to look at, or the order is randomized. The choice says nothing about the reader's own views.

## Screen 3: what the survey found

The two cards use the same sentences. Only the group and its numbers change. The "Your guess" line is left out when the reader did not guess.

### Card: Democrats

> **Democrats in this 2022 survey**
> Average answer: 3.73 on the 0 to 10 scale.
> Your guess: [number].
> Answers varied around that average. The standard deviation, a measure of spread, was 2.68 scale points.
> An average does not describe any one person.

### Card: Republicans

> **Republicans in this 2022 survey**
> Average answer: 7.34 on the 0 to 10 scale.
> Your guess: [number].
> Answers varied around that average. The standard deviation, a measure of spread, was 2.59 scale points.
> An average does not describe any one person.

> [ See the other group ]   [ About this survey ]   [ Done ]

**About this survey:** Study 1 of Dias, Lelkes and Pearl, a quota-matched U.S. online panel, June 27 to July 8, 2022. Party groups include people who lean to a party. These are rounded figures without uncertainty for each group, and they may not describe opinion today. [Method and sources](../reports/perception-gaps.md).

## Choices in this draft

| Choice | Reason |
|---|---|
| No score, grade, red or green | A guess that differs from a survey average is not a fault. |
| No "people like you got this wrong" | It would frame a party as the problem, and we don't know the reader's party. |
| Spread is shown, not guessed | One slider cannot capture variety, and we have no matching format to check such a guess. |
| The study participants' guesses are left out | They used a token task, so a slider guess is not comparable with theirs. |

## Test before building

Ask a few readers, without collecting their political views:

1. How would you leave this screen? Pass: they find "No thanks" or "Skip" unaided.
2. What does the average tell you about one person? Pass: they say it doesn't tell them that person's answer.
3. Did either card seem to blame or praise a group? Record the phrase that caused it.
4. What does "standard deviation" mean here? If readers can't say, replace the number with a tested visual or remove it.

Revise or stop if readers feel pushed to answer, or read the screen as a verdict on a party.
