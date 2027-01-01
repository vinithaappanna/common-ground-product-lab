# Practice backlog: 66 small tasks

Ordered as a learning path, not a promise to ship every idea. Start at the top of each unblocked topic. Pick one task at a time (roughly 30 minutes to three hours), do its check, then write one dated line in the learning log. In the lab, use existing aggregates, explicitly labeled scenario assumptions, or test-only fixtures. Never add mock findings to reports or use personal data.

Perception-gaps progress: the [Study 1 evidence note](../reports/perception-gaps.md) covers 19–21. The [scale check](../src/dialogue_lab/perception.py) and [tests](../tests/test_perception.py) cover 22. The evidence note now also shows the checked signed gaps (23). It also explains the absolute gap and why opposite errors can cancel (24). The overlap calculation now passes test-only examples (25). A chart now shows estimated and reported spread side by side for both directions (26). The evidence note now separates guessing the average from guessing variety, with a draft product reading for each (27). The [study audit](../reports/perception-study-audit.md) records arms and years and keeps pooled numbers out (28). The chart alternate text now names who guessed and who was measured, and a test holds it (29). A [feedback screen draft](perception-feedback-screen.md) can be skipped and treats both parties alike; readers have not tested it (30). A [workshop source review](workshop-source-review.md) picks a candidate and records why it is not cleared (31). The access-gate recheck (32) follows the separate source revisit; [politeness, accusation and constructive dialogue](constructs.md) are now defined separately (33). A [cue rubric](cue-rubric.md) now drafts question and acknowledgment rules with likely false positives (34). [Two surface checks](../src/dialogue_lab/cues.py) now pass [tests on invented strings](../tests/test_cues.py), including known errors (35). A [cohort rule](conversation-cohort-rule.md) now states what must be excluded or transformed before any authorized data (36). [Leakage tests](../tests/test_early_turns.py) now keep later turns, labels and paired conversations apart on invented fixtures (37). Next, specify a transparent workshop baseline (38).

| ID | Task | Done when |
|---:|---|---|
| 01 | Rebuild the CES example on a fresh checkout | Follow only README instructions and fix one point where a beginner gets stuck. |
| 02 | Trace a weighted estimate by hand | The methods note explains numerator, denominator, and why the unweighted base is separate. |
| 03 | Explain party-ID coding | The glossary distinguishes Independent, Other and Not sure, and notes what is not measured. |
| 04 | Add a check for one rewritten question | A changed stem or response scale prompts a review rather than being treated as comparable. |
| 05 | Add a test for an all-missing party group | The test fails if an estimate or base leaks from the suppressed group. |
| 06 | Audit the suppression/complement rule | The notes show why releasing a total can reveal a withheld cell. |
| 07 | Add a newcomer-friendly data-flow map | The diagram labels which step can read source records and which steps see aggregates only. |
| 08 | Compare weighted and unweighted shares in a method note | Both are labeled and the note names one reason a product decision might differ. |
| 09 | Review approximate interval wording | A reader can explain which types of uncertainty the intervals cannot cover. |
| 10 | Try a second pre-election binary issue | A draft lists exact wording, timing and codes before reporting any numbers. |
| 11 | Sketch a neutral overlap prompt | The prompt makes room for different reasons and does not imply unanimity. |
| 12 | Test dashboard navigation without a mouse | A short checklist records focus order, filters and table access on one browser. |
| 13 | Check chart readability in grayscale | Place labels or a pattern where color alone would carry meaning. |
| 14 | Write a dashboard empty-state usability task | The test checks that clearing all filters gives a useful next step and no fake values. |
| 15 | Make chart-to-table terminology consistent | The labels match the codebook and names do not change with a filter. |
| 16 | Draft a source-version change playbook | Include tests for question text, release ID and permission before a pin changes. |
| 17 | Add a source-download failure case | A controlled failure does not replace any reviewed file or update the changelog. |
| 18 | Document the difference between polling and opinion data | A source note distinguishes vote returns, legislator roll calls, and surveyed attitudes. |
| 19 | Read the perception study design | The note links distribution elicitation and self-report measurement to the relevant sample. |
| 20 | Find a source-backed aggregate reuse path | List the licensed files sufficient for one result; keep raw responses out if possible. |
| 21 | Choose one perception comparison and write a key | Every data point has issue, target party, observer party, sample, and scale. |
| 22 | Add a test rejecting mismatched perception scales | An invalid scale fails before any chart can be generated. |
| 23 | Compute one signed perception error | Define positive and negative direction and show the source comparator. |
| 24 | Compute one absolute perception error | Explain why averaging signed errors can hide opposing mistakes. |
| 25 | Measure distribution overlap on a shared scale | Validate bounded outputs using simple hand-checkable examples in tests only. |
| 26 | Show estimated vs. reported disagreement side by side | Both directions use the same visual scale and the source note identifies the sample. |
| 27 | Separate perception of the average from perceived diversity | The report names two different product interpretations. |
| 28 | Audit study arms and years | Exclude pooled numbers unless the lab can justify matching or pooling the samples. |
| 29 | Add a perception-chart alternate text | The description says which party is guessing and which party is measured. |
| 30 | Draft a perception feedback screen | A reader can decline the comparison; it does not frame one party as the problem. |
| 31 | Choose one publicly licensed workshop cue source | Save the corpus-specific license link, version, and privacy review. |
| 32 | Review ChangeMyView and Gone Awry access gates | Recheck annotation rights and whether a genuinely non-personal input is available before classification. |
| 33 | Define construct and proxy | Write a distinction between politeness annotation, accusation, and constructive dialogue. |
| 34 | Design a cue rubric | Specify a question cue, acknowledgment cue, and likely false positives without real quotations. |
| 35 | Check simple cue extraction on test-only strings | Tests cover punctuation, negation, and Unicode, with strings marked as fixtures. |
| 36 | Document a coarse conversation cohort rule | The plan specifies what must be excluded or transformed before authorized data enter the lab. |
| 37 | Write a leakage test for early-turn evaluation | Attack labels, future turns and paired conversations cannot cross the evaluation boundary. |
| 38 | Specify a transparent workshop baseline | A reader can trace features and scores; no paid API, identities, or person-level output is needed. |
| 39 | Compare recall with false positives | The evaluation note explains how workshop goals determine which mistake matters. |
| 40 | Write a workshop evidence limit | The report says which online patterns would still need a facilitated-dialogue study. |
| 41 | Select ACS tables for aggregate scenarios | Document the release, universe and uncertainty for region and demographic margins. |
| 42 | Specify scenario parameters for group formation | Separate Census-calibrated geography from explicitly assumed preferences and availability. |
| 43 | Create a deterministic random-seat baseline | Same seed yields the same groups; no source person becomes a simulated seat. |
| 44 | Add an unfilled-group report | It explains leftover seats, empty groups and which constraint went unmet. |
| 45 | Implement one coarse stratification rule | The matching report compares composition and fill to the random baseline with the same inputs. |
| 46 | Prototype one hard availability constraint | The test proves a simulated seat never goes to an unavailable time. |
| 47 | Add a feasible-size check | An impossible minimum group size produces a clear reason and no silent drop. |
| 48 | Write an aggregate representation metric | Compare with the available pool and explain why ACS is not that pool. |
| 49 | Stress-test matching at low signup counts | Report how fill and wait change, without claiming improved dialogue. |
| 50 | Compare strategies across multiple fixed seeds | Report variation and say whether a recommendation depends on one random draw. |
| 51 | Add a constraint tradeoff view | Show which additional requirements cost seats or wait time and why. |
| 52 | Add a simulated travel/timezone constraint | The scenario doc defines timezone choices and exercises a boundary case. |
| 53 | Draft a privacy-first matching preference form | It makes optional inputs and participant control explicit and asks for no unnecessary traits. |
| 54 | Pilot the north-star wording on paper | List two ways people could interpret constructive or safe and revise the wording. |
| 55 | Define completion and survey-coverage counts | A metric card states handling of missing surveys and intentional early exit. |
| 56 | Add a no-show vs. cancellation funnel definition | Denominators, ineligible records and measurement windows are explicit. |
| 57 | Define a complete 30-day return cohort | The examples explain follow-up censoring and unequal session opportunity. |
| 58 | Create a guardrail checklist | Publish proposed checks for access, wait time, safety reports and survey burden. |
| 59 | Draft a before/after analysis plan | Include paired response coverage and distinguish change from causal impact. |
| 60 | Pick one experiment randomization unit | Explain the participant-versus-session tradeoff and possible spillover. |
| 61 | Draft a rule to ship, revise or stop | Tie minimum useful effect and safety guardrails to a product decision. |
| 62 | Rehearse the interview guide without collecting data | Replace two leading prompts with questions about observed actions or events. |
| 63 | Draw the journey map for one event pathway | Each step identifies one unknown and a safe research method. |
| 64 | Design a facilitator handoff note | Document a testable next iteration without identities, quotations or sensitive details. |
| 65 | Write a 30-minute lab demonstration | A newcomer can explain a chart, one assumption and one decision before opening code. |
| 66 | Review the roadmap against its original questions | Mark each program question answered, partial or open; propose one next action per gap. |
