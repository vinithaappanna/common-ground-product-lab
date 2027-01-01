# Learning log

## 2026-12-17 · Establish the lab

- **Built or learned:** Set up the repo map, data-source rules, and the boundary between a product question and an empirical claim.
- **Product takeaway:** Define what evidence would change a decision before picking a chart.
- **How I'd apply this at work:** Ask which decision a research request is meant to inform, then choose the minimum safe data needed to answer it.

## 2026-12-17 · One question, five distributions

- **Built or learned:** Compared weighted support and opposition for a single CES item, with full wording, approximate intervals and minimum cell size rules.
- **Product takeaway:** Similar answers leave room for very different reasons and tradeoffs. A chart can identify a starting point for dialogue, not a predetermined conclusion.
- **How I'd apply this at work:** Use documented overlap to open a session with an exploratory question, then ask what people mean rather than assuming they agree.

## 2026-12-17 · Make trustworthy results easy to inspect

- **Built or learned:** Put the same reviewed aggregate behind a report and a filterable Streamlit chart. Set up validation on every refresh and test that an unchanged run makes no commit.
- **Product takeaway:** Interactivity should reveal detail without hiding context. Automation should reduce maintenance, not create an activity signal.
- **How I'd apply this at work:** Keep a reliable last-known-good view, explain a validation stop, and choose when a changed source deserves human review.

## 2026-12-17 · Plan the next practice rounds

- **Built or learned:** Turned the roadmap into small tasks with a concrete check, proposed a metric framework, and drafted ways to test product decisions without assuming the answer.
- **Product takeaway:** Rank work by what it helps us learn, not by how visible the feature looks. A source with open questions can remain on hold without stopping everything.
- **How I'd apply this at work:** Ask the team to name the first decision, define what success means, and put the shortest useful test ahead of the larger feature.

## 2026-12-17 · Compare the center and the spread

- **Built or learned:** Matched the source's public means and spread tables for one historical question and both cross-party guessing directions, without reading respondent records.
- **Product takeaway:** A guess about a group's average can be close even when the guess makes the group look more uniform than the survey answers show.
- **How I'd apply this at work:** Test whether showing the spread helps readers describe a group without treating its average as a description of every member.

## 2026-12-18 · Check the scale before comparing guesses

- **Built or learned:** Added a comparison check that rejects changed question wording, ranges, bins and reversed endpoints before the values reach a calculator or chart.
- **Product takeaway:** Even identical-looking axes can put two numbers side by side that do not mean the same thing.
- **How I'd apply this at work:** Treat comparability as a requirement for the feedback screen. If a source changes its question or response choices, show the examples separately until the method is reviewed.

## 2026-12-19 · Label which way the guess differed

- **Built or learned:** Added signed gaps for average position and spread in both Study 1 guessing directions. The code checks the input pair before subtracting and the report shows each benchmark.
- **Product takeaway:** A minus sign has no useful meaning without an axis and a benchmark. Here it can mean a lower guessed position or a narrower guessed spread, depending on the measure.
- **How I'd apply this at work:** Label the feedback in words and keep position and spread separate. Avoid a single accuracy badge that hides the direction of the difference.

## 2026-12-20 · Separate size from direction

- **Built or learned:** Added a checked absolute gap and a test showing that opposite signed gaps can average to zero. The report works through one comparison from the public tables.
- **Product takeaway:** A near-zero average signed gap can hide errors in both directions. An absolute gap answers how far off a comparison was, but not which way.
- **How I'd apply this at work:** Put the size and direction next to the benchmark in feedback, and don't present a gap between group averages as a score for individual participants.

## 2026-12-21 · Know when an overlap score is possible

- **Built or learned:** Added an overlap calculation with tests for identical, disjoint and partly shared distributions on the same response scale.
- **Product takeaway:** Averages and spread do not show which answer choices people shared. An overlap score needs usable data for every bin, and it treats near misses and distant misses alike.
- **How I'd apply this at work:** Leave the overlap score out when the source only supports position and spread. Make that limit visible so readers know what the comparison can answer.

## 2026-12-22 · Put the guess next to the answer it guesses

- **Built or learned:** Drew estimated and self-reported spread for both guessing directions on one axis, with tests that every bar uses the same scale and matches the report table.
- **Product takeaway:** A comparison chart needs to say who guessed and whose answers set the benchmark on the bars themselves. Without that, "Republicans" could mean the guessers or the people guessed about.
- **How I'd apply this at work:** Before testing whether a feedback screen changes anything, ask a few readers to say who each bar is about. Fix the labels if they can't.

## 2026-12-23 · Ask one question at a time

- **Built or learned:** Wrote separate draft prompts and product readings for guessing a party's average answer and guessing how much its members differ.
- **Product takeaway:** "Perception accuracy" is too broad for one metric. Position and variety need their own prompts, benchmarks and feedback.
- **How I'd apply this at work:** When someone proposes an accuracy measure, ask which belief it measures and what answer it is checked against. Try each prompt with a few readers before scoring either.

## 2026-12-24 · A large total is not one large sample

- **Built or learned:** Audited the five studies' recruitment, formats and field dates, and recorded why the lab does not pool their numbers.
- **Product takeaway:** 9,405 participants sounds like one strong base, but they answered in different formats, from different recruitment sources, in different months.
- **How I'd apply this at work:** Before adding up results from several cohorts or pilots, list what differed between them. If the question or format changed, report them side by side.

## 2026-12-25 · Write the chart for someone who can't see it

- **Built or learned:** Rewrote the spread chart's alternate text to give the item, the measure, the axis, both guessing directions and the limit. Tests keep the report and the image file in step.
- **Product takeaway:** "Republicans 2.59" is ambiguous without the picture. A full sentence has to say who guessed and whose answers were measured.
- **How I'd apply this at work:** Review feedback screens by reading them aloud. If a listener can't tell which party a number is about, rewrite it before changing the design. Still to do: try this text with a screen reader.

## 2026-12-26 · Let people say no

- **Built or learned:** Drafted a three-screen perception check that can be skipped at every step, with matching cards for both parties and tests that keep them matched.
- **Product takeaway:** Feedback about another group can feel like a test of the reader. A real exit, no score and identical wording reduce ways the screen could assign blame.
- **How I'd apply this at work:** Before building, ask readers how they would leave and whether either group seemed blamed or praised. Treat a failed answer as a reason to rewrite.

## 2026-12-27 · A license label is only the first check

- **Built or learned:** Chose a candidate for politeness cues and reviewed it. The package label and the terms for its source text do not obviously agree, and the text can be traced to authors. No data was downloaded.
- **Product takeaway:** A public, openly labeled dataset can still be unsuitable. Reuse rights and privacy are separate questions, and both need a yes.
- **How I'd apply this at work:** Before using conversation data to build a coaching feature, ask who wrote it, on what terms and whether they could be found from the text.

## 2026-12-28 · Name what was measured

- **Built or learned:** Separated a politeness rating, a personal attack label and the goal of constructive dialogue, with invented lines that show where they can disagree.
- **Product takeaway:** A polite line can carry an accusation, and a blunt correction can help. A tone score alone would blur the two.
- **How I'd apply this at work:** Ask what a feature actually detects and name it that. Check the larger goal with participants instead of inferring it from wording.

## 2026-12-29 · A question mark is not curiosity

- **Built or learned:** Drafted marking rules for questions and acknowledgments, with invented lines that a simple text match would get wrong.
- **Product takeaway:** "Questions asked" is easy to count and easy to misread. A loaded question looks like an open one to a punctuation check.
- **How I'd apply this at work:** Before putting a cue on a dashboard or in coaching feedback, have two people mark the same lines and look at where they disagree. Don't score participants on raw counts.

## 2026-12-30 · Keep the wrong answers in the tests

- **Built or learned:** Wrote two text checks, for question marks and restating phrases, with tests for punctuation, negation, Unicode and cases they get wrong.
- **Product takeaway:** A check can pass every test and still not measure the behavior we care about. "I hear you, but you're wrong" matches the phrase list.
- **How I'd apply this at work:** Ask for a detector's known misses and false matches next to its test results, and name it after the text it finds.

## 2026-12-31 · Decide what gets left out before looking

- **Built or learned:** Wrote exclusion, transformation and release rules for a future conversation cohort. Also found that the scheduled data refresh had been failing since December 22 while the code checks passed.
- **Product takeaway:** Cohort rules chosen after seeing results can steer the answer. And a passing code check does not show that a scheduled job ran.
- **How I'd apply this at work:** Fix who is included before analysis. Give each scheduled job an owner who hears about failures.

## 2026-12-31 · Read the failing run's own log

- **Built or learned:** Moved the data refresh from daily to weekly and tested it once. The run logs show HTTP 403 from the publisher, while an outside test had shown 429.
- **Product takeaway:** An error seen from somewhere else is a clue, not the diagnosis. Running less often does not answer a refusal.
- **How I'd apply this at work:** Read the failed job's own output before naming a cause or choosing a fix.

## 2027-01-01 · A forecast must not see the ending

- **Built or learned:** Added checks that keep later turns and attack labels out of an early-turn view and keep paired conversations on one side of an evaluation split.
- **Product takeaway:** A warning tool can look accurate in testing if it saw clues that would not exist when the warning is needed.
- **How I'd apply this at work:** Ask what the model could see at the moment it would act, and whether related examples sat on both sides of the test.
