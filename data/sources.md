# Public source register

Checked 2026-12-17 against the linked publishers. A catalog listing is not proof that every file can be reused. Only publish aggregate, disclosure-safe outputs.

**Refresh status (2026-12-31): the scheduled data refresh is failing.** Every [scheduled run](https://github.com/vinithaappanna/common-ground-product-lab/actions/workflows/refresh.yml) from December 22 to 30 stopped at the source refresh step. The last successful run was December 21. The published CES table and chart are unchanged and have not been re-checked against the source since then. A test request from outside GitHub returned HTTP 429 (too many requests); we have not confirmed the cause inside the scheduled runs.

| Source | Role and reuse status |
|---|---|
| [Cooperative Election Study 2024 Common Content](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi%3A10.7910%2FDVN%2FX11EP6) | First overlap study. Public file listing, CC0 1.0. Cite the exact version. No respondent records in the repository. |
| [Dias, Lelkes & Pearl replication data](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi%3A10.7910%2FDVN%2FRX37FT) | Perception gaps. Public V3 study materials, CC0 1.0. The [first perception-gaps analysis](../reports/perception-gaps.md) uses only the public Study 1 means and SDs tables, with source file IDs, sample and scale documented. No respondent files used. |
| [Census ACS 2024 table-based summary](https://www.census.gov/programs-surveys/acs/data/summary-file.2024.html) | Public 2020–2024 five-year aggregate tables. Cite vintage, source and margins of error. No microdata. |
| [ANES 2024 Time Series](https://electionstudies.org/data-center/2024-time-series-study/) | Later sensitivity check. [Terms](https://electionstudies.org/ufaqs/can-i-disseminate-datasets-that-i-have-created-using-anes-data/) allow public-release derivatives with a source link. No restricted data. |
| [General Social Survey](https://gss.norc.org/get-the-data/stata.html) | Historical sensitivity check. [NORC asks for responsible, cited use](https://gss.norc.org/terms-and-conditions.html); raw redistribution not cleared. |
| [Pew Political Polarization Survey](https://www.pewresearch.org/dataset/2014-political-polarization-survey/) | Optional comparison. Account and term acceptance required; [non-ATP terms](https://www.pewresearch.org/about/terms-and-conditions/) limit republication to excerpts with conditions. No automated retrieval. |
| [MIT Election Lab county presidential returns](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi%3A10.7910%2FDVN%2FVOQCHQ) | Optional aggregate context, CC0 1.0. Returns do not describe individual attitudes. |
| [Voteview](https://voteview.com/data) | Optional reference for congressional behavior. Public downloads listed; redistribution license not confirmed. No ingestion planned. |
| [Wikipedia Talk Pages Corpus](https://convokit.cornell.edu/documentation/wiki.html) | CC BY-SA 4.0. Distinct from the labeled derailment package. No text or speaker details may be published here. |
| [Stanford Politeness Corpus (Wikipedia)](https://convokit.cornell.edu/documentation/wiki_politeness.html) | Candidate for politeness cues only, **not cleared**: the package says CC BY 4.0, the source text is under Wikimedia CC BY-SA terms, and it holds usernames and free text. See the [review](../docs/workshop-source-review.md). Its score is not a derailment label. |
| [Conversations Gone Awry (Wiki)](https://convokit.cornell.edu/documentation/awry.html) and [Winning Arguments (ChangeMyView)](https://convokit.cornell.edu/documentation/winning.html) | Public archive listings; package-specific reuse rights not confirmed. Check permissions and personal-data risk before use. No ingestion, redistribution or scheduled refresh. |
