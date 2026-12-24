# Which perception studies can we combine?

**Decision:** none, for now. The lab's perceived-versus-reported comparisons use Study 1 only. We publish no pooled numbers.

Dias, Lelkes and Pearl report five studies with 9,405 participants in total. The total does not mean 9,405 people answered one comparable question. Source: the [online appendix][appendix] (version dated July 15, 2024), "Detailed Methods for Studies 1–5", and the [article][article].

| Study | Fielded | Recruited from | Participants | What participants were assigned to |
|---|---|---|---:|---|
| 1 | June 27 to July 8, 2022 | Bovitz Forthright online panel, quota-matched to U.S. adults | 2,069 | One of three issues. Everyone placed both parties with tokens. |
| 2 | October 4 to 5, 2022 | Amazon Mechanical Turk, CloudResearch approved panelists | 1,887 | One of three issues, then one of three formats: tokens, tokens with an accuracy payment, or a single guess about "most" members of each party. |
| 3 | December 16, 2022 | Amazon Mechanical Turk, CloudResearch approved panelists | 2,369 | One of three issues, then tokens or a single "average" guess, about the other party. |
| 4 | September 19, 2023 | CloudResearch panel | 1,000 | One of five topics, two of them non-political. Tokens for two groups. |
| 5 | October 10, 2023 | Amazon Mechanical Turk, CloudResearch approved panelists | 2,080 | One of three issues, then tokens about the other party (followed later by an "average" guess) or only the "average" guess. |

The three issues are abortion access, border control and gun control. Studies 1, 2, 3 and 5 recruited Republicans and Democrats, including leaners. Study 4 recruited American adults and let people who leaned to neither party answer the non-political topics.

## Why we don't pool them

- **Different samples.** Study 1 is a quota-matched panel. The others are convenience samples. The article treats Study 1 as its demographically representative sample. Quota matching is not a random sample of the country.
- **Different formats.** A single guess and a 20-token distribution are different tasks. A payment for accuracy is a separate condition, and the appendix reports that it shifted some perceived averages.
- **Different times.** The studies span June 2022 to October 2023. A later guess set against Study 1's answers would mix a change in time with a change in sample.
- **A recording error in Study 2.** The appendix says answers to the paid other-party question were not recorded for part of the fieldwork. The authors fixed it and ran a check on the 927 people who took part afterward. A future use of Study 2 needs to handle this first.

The authors do combine studies for some of their own analyses, including regressions that account for which study a person was in. That does not justify averaging the studies' accuracy figures in this lab.

**A lookalike table to avoid.** The appendix's Supplementary Table 2 lists an average and SD for every study. Those summarize the combined token placements (a "typical" distribution). They are not the average of each person's spread used in our [perception-gaps report](perception-gaps.md), so the two should not be swapped or compared.

**One date to treat with care.** The appendix says the Study 2 follow-up ran "between December 23 and January 6, 2022", although Study 2 itself was fielded in October 2022. We have not confirmed the intended year and use nothing from the follow-up.

## What would change the decision

Before combining any two studies, write down the question being answered and show that the issue, wording, scale, format, party groups and benchmark match. Then explain how differences in recruitment and timing are handled, with someone qualified in survey methods reviewing the plan. Until then, show studies separately.

The [comparison check](../src/dialogue_lab/perception.py) already rejects a guess and a benchmark that carry different study labels. It cannot stop someone from averaging finished results, so this rule also needs review by a person.

This audit reads the published descriptions only. No respondent files were opened, and the arm sizes were not recomputed.

[article]: https://www.cambridge.org/core/journals/political-science-research-and-methods/article/american-partisans-vastly-underestimate-the-diversity-of-other-partisans-policy-attitudes/CD71B9D75D10CFA0A9A07501E1CCD81A
[appendix]: https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS2049847024000360/resource/name/S2049847024000360sup001.pdf
