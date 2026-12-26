# Perception gaps: average position versus spread

**Product question:** If we want people to notice differences of opinion within a group, is showing the group's average enough?

**What this example shows:** In one 2022 survey item about gun control, both parties' aggregate guesses about the other party's average position were closer to the survey benchmarks than their guesses about how widely the other party's answers varied. A feedback screen that shows only averages would miss that distinction.

## One issue, both directions

| Who guessed | Whose attitudes they guessed | Perceived average position | Self-reported average position | Perceived spread (SD) | Self-reported spread (SD) |
|---|---|---:|---:|---:|---:|
| Democrats | Republicans | 6.82 | 7.34 | 1.24 | 2.59 |
| Republicans | Democrats | 3.72 | 3.73 | 1.13 | 2.68 |

### Estimated and reported spread, side by side

![Bar chart for one 2022 gun control item answered on a 0 to 10 scale. Spread is the standard deviation in scale points, shown on a 0 to 3 axis. Democrats guessed how spread out the views of Republicans were: 1.24. The spread measured from the answers of Republicans was 2.59. Republicans guessed how spread out the views of Democrats were: 1.13. The spread measured from the answers of Democrats was 2.68. These are group summaries, not answer distributions or overlap.](perception-spread.svg)

In both directions the estimated spread is narrower than the self-reported one. Both use the same 0 to 3 axis of standard deviation, which is not the 0 to 10 answer scale. The bars do not show which answers people chose. The [values](../data/perception-study1-spread.json) come from the table above, and `PYTHONPATH=src python -m dialogue_lab.spread_chart` redraws the [chart](perception-spread.svg).

### Which way did the guesses differ?

The **signed gap** is the perceived value minus the self-reported benchmark, in scale points. A negative average-position gap puts the guess lower on this item's 0–10 scale. A negative spread gap means the guess is narrower than the self-reported spread. Positive values mean higher or wider, respectively; zero means the two values match at the precision available.

| Who guessed | Whose attitudes they guessed | Average-position gap | Spread gap (SD) |
|---|---|---:|---:|
| Democrats | Republicans | -0.52 | -1.35 |
| Republicans | Democrats | -0.01 | -1.55 |

For example, the first spread gap is 1.24 − 2.59 = −1.35. Both directions show narrower perceived spread. These gaps are differences of the rounded public table entries, not estimates from individual responses. A negative sign is not a bad score, and a near-zero aggregate gap does not mean that individuals guessed correctly.

### How far off were the guesses?

An **absolute gap** is the distance between a guess and its benchmark, regardless of direction. For the first row, the average-position gap is **0.52 scale points** in absolute terms, while the spread gap is **1.35 scale points**. The signed values above tell us what the absolute values leave out: the guessed position was lower on this scale and the guessed spread was narrower.

If one signed gap is positive and another equally negative, their average is zero even though neither guess matched its benchmark. Taking the absolute value *after* averaging doesn't solve that. This report keeps guesses separate by party direction and measure. An absolute gap between published aggregates is not the mean absolute error of the people who answered the survey; the public table doesn't let us compute that.

**Item and scale.** This is the `Gun Control` item in Study 1 of Dias, Lelkes and Pearl, not the separate background-check question in the lab's CES report. The 11-point scale ran from 0 (the Second Amendment should be repealed or does not apply to citizens, and guns should be outlawed) to 10 (it protects the right to arms and guns should not be regulated). See the [study appendix][appendix] for the full wording.

**Who answered.** Study 1 recruited 2,069 respondents between June 27 and July 8, 2022, from a U.S. online panel quota-matched on age, gender, education, Census region and race. The study's party groups include leaners; people who leaned toward neither party were excluded. The total is for the entire study, not the base for either row. Respondents were assigned one of three issues.

**How the columns differ.** Each respondent first placed their own view on the scale, then used 20 tokens per target party to guess where its members would place theirs. For the perceived columns, the researchers computed the average position and standard deviation (SD), a measure of spread, of each respondent's guesses, then averaged those summaries within the guessing party. For the self-reported columns, they computed the mean and SD of respondents' own answers within the target party on the same item. Averaging each respondent's SD is not the same as taking the SD of everyone's guesses pooled together.

## Reproduce the table without respondent data

1. Open Harvard Dataverse's [released Version 3.0 record][version]. The dataset license is CC0 1.0. Use only the public [means table][means] (`moments_of_perceived_dist_means.txt`) and [SDs table][sds] (`moments_of_perceived_dist_sds.txt`). Both are labeled Study 1.
2. In each file, select `Gun Control` and the two rows where the participant's party differs from the target party. Use the ordered key **study + issue + observer party + target party + response scale**. Do not join on target party alone or use the CES item as a benchmark.
3. Take `Mean` and `Reality` from each table. In the means table, these are the perceived and self-reported average positions. In the SDs table, they are the perceived and self-reported spreads. The column named `SD` in the source tables is the variation across respondents' guesses, not the average perceived spread used here. The [replication script][script] documents the grouping and benchmark; it is not needed to recreate this table and was not run.

**Reuse rule.** Before passing a pair to a future calculator or chart, use the [scale check](../src/dialogue_lab/perception.py). The two inputs must match on the study, issue and party comparison, the source-specific wording ID, the exact response points and the direction of both endpoints. Equal endpoints alone do not make a 6-point and an 11-point scale comparable. This checks declared metadata; it does not independently verify a source's question wording.

### When can we measure distribution overlap?

[The overlap calculation](../src/dialogue_lab/perception.py) adds the smaller of the two shares at each matching response point. The result can range from no shared mass to identical shares. A poor match one point away counts the same as a poor match several points away; the method scores exact bins, not distance. It requires two complete, comparable distributions and never fills missing or suppressed bins with zeros. The two public tables used for this report give summary measures, not bin counts, so we report no overlap score. Only hand-checkable test fixtures exercise the calculation.

**Limits.** These are rounded, descriptive aggregates for one historical item. The two source tables do not supply the row-specific bases or uncertainty for these comparisons, so this report does not give confidence intervals, test significance, rank the parties by accuracy or claim the nearly equal averages establish agreement. Aggregate guesses can look close even when individuals make very different guesses. Neither an average nor a standard deviation recovers the full shape of a distribution or how much the two parties' views overlap. Self-reports do not measure behavior or current opinion.

**Design decision to test.** In a small usability test, compare an average-only screen with one that also shows the within-party spread when a suitable source supports it. Ask people to explain what each view tells them and what it does not. Use the same scale, wording and treatment for both parties. This study does not tell us whether either screen improves dialogue.

## Two questions a product could ask

A guess about the average and a guess about variety answer different questions. A screen should say which one it is giving feedback on. The wording below is a draft for testing, not the study's survey wording, and has not been tried with readers.

### 1. Where does the other party stand, on average?

- **Draft prompt:** "Where do you think the average answer among the other party falls on this 0 to 10 scale?"
- **What feedback could say:** how far the guess was from the group's average answer, and in which direction.
- **Product interpretation:** this is about a belief about position. It could help someone check an assumption about where the group sits.
- **What it can't tell us:** whether most members answer near that average. Very different sets of answers can share one average.

### 2. How much do people in the other party differ from each other?

- **Draft prompt:** "Do you think people in the other party mostly give similar answers, or answers spread across the scale?"
- **What feedback could say:** how the spread of the group's own answers compared with the reader's expectation.
- **Product interpretation:** this is about a belief about variety. It could remind someone that one member may not answer like the group average.
- **What it can't tell us:** which answers people chose, how many sit near either end, or how any particular person answers.

In the Study 1 row where Republicans guessed about Democrats, the average-position gap was -0.01 scale points and the spread gap was -1.55. Feedback on the first question alone would show an aggregate guess very close to the benchmark and leave out the difference in spread. That is one item and a comparison of group summaries, so it says nothing about any one reader.

A free-choice prompt like the second one does not produce a standard deviation. Before a product scores it, it needs a defined answer format and a matching benchmark. Until then, show the group's variety as information, without marking the reader right or wrong.

A [draft feedback screen](../docs/perception-feedback-screen.md) turns this into something to test with readers.

The article describes four more studies. The [study audit](perception-study-audit.md) explains why their numbers are not combined with these.

**Study:** Dias, Lelkes and Pearl, [*American partisans vastly under-estimate the diversity of other partisans' policy attitudes*][article], Figure 4 and online appendix.

[article]: https://www.cambridge.org/core/journals/political-science-research-and-methods/article/american-partisans-vastly-underestimate-the-diversity-of-other-partisans-policy-attitudes/CD71B9D75D10CFA0A9A07501E1CCD81A
[appendix]: https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS2049847024000360/resource/name/S2049847024000360sup001.pdf
[version]: https://dataverse.harvard.edu/api/datasets/:persistentId/versions/3.0?persistentId=doi:10.7910/DVN/RX37FT
[means]: https://dataverse.harvard.edu/api/access/datafile/10338416
[sds]: https://dataverse.harvard.edu/api/access/datafile/10338412
[script]: https://dataverse.harvard.edu/api/access/datafile/10338407
