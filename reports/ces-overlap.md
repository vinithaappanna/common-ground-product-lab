# Issue overlap: Background checks on all gun sales

The 2024 pre-election Cooperative Election Study asked: "On the issue of gun regulation, do you support or oppose a proposal that would do the following?" This analysis uses the item **"Require criminal background checks on all gun sales"** and the question "Generally speaking, do you think of yourself as a ...?" to group answers by self-reported party.

![Support and opposition by self-reported party in the 2024 pre-election survey. The table gives exact values.](ces-overlap.svg)

| Self-reported party | Unweighted base | Weighted support | Approx. 95% interval for support | Weighted oppose | Approx. 95% interval for oppose |
|---|---:|---:|---:|---:|---:|
| Democrat | 22,981 | 97.7% | 97.3% to 98.0% | 2.3% | 2.0% to 2.7% |
| Republican | 15,911 | 89.4% | 88.6% to 90.2% | 10.6% | 9.8% to 11.4% |
| Independent | 16,292 | 90.6% | 89.7% to 91.4% | 9.4% | 8.6% to 10.3% |
| Other | 2,371 | 84.2% | 81.4% to 86.6% | 15.8% | 13.4% to 18.6% |
| Not sure | 2,442 | 89.4% | 87.1% to 91.4% | 10.6% | 9.1% to 12.9% |

**What this means:** Support was the more common answer across all five party-ID categories for this item at the time of the survey. The strength of support differed by category. That suggests a possible conversation prompt: "What would you want a background-check policy to accomplish, and what tradeoffs concern you?" The survey does not tell us why people answered as they did, whether they agree on implementation, or whether using that prompt improves a discussion.

## Method and uncertainty

- [CES Common Content, 2024, version 9.0](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi%3A10.7910%2FDVN%2FX11EP6&version=9.0), CC0 1.0. [Study guide and codebook](https://dataverse.harvard.edu/file.xhtml?fileId=12050326&version=9.0). The item is `CC24_321c`. The pre-election adult weight is `commonweight`; the party question is `pid3`. Not sure refers to party ID, not to the issue response, which offered only Support or Oppose.
- Divide the sum of the relevant answer's weights by all valid answer weights in the same category. The base is the unweighted count of valid answers. Reconcile input party totals and unweighted response counts with the codebook. Publish neither response share nor base for a category if either cell has fewer than 30 valid responses; publish no cross-category total in the aggregate output.
- Intervals use the Wilson formula with Kish effective sample size, `(sum(weights)^2) / sum(weights^2)`, in place of the raw count. This accounts for unequal weights approximately. It is not full survey-design inference and does not capture panel selection, question framing or systematic bias. It is not a test of significance across groups.
- This is one historical, self-reported survey item; it is not a current poll, a causal estimate or an evaluation of a dialogue program. The survey does not measure what other partisans think these groups believe; that requires a separate, matched perception question.

Run `make setup`, then `make refresh` (requires `curl` and downloads the pinned 175 MiB source to an automatically removed temporary file). `make test` verifies validation, weighting, suppression and correspondence between the aggregate and chart. The repository publishes no respondent records.
