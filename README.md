# Common Ground Product Lab

An independent, nonpartisan practice lab for designing and measuring constructive dialogue across differences. It explores what a product team could build and test. It does not describe how any organization runs its programs.

## Start here

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and GNU Make.
2. Run `make setup` from the repository root. This installs the locked Python environment; it does not fetch survey data.
3. Read [the project map](docs/start-here.md) and [the learning log](LEARNING_LOG.md). Start with the [first CES analysis](reports/ces-overlap.md). To recreate the chart, run `make refresh` with `curl` installed. Run `make dashboard` to explore the published aggregate in Streamlit. Nothing in the dashboard contacts survey participants or loads record-level data.

## Questions this lab asks

| Program | Product question | Planned method |
|---|---|---|
| Workshops | Which early conversational behaviors are worth teaching and testing? | Compare simple cues such as questions and acknowledging another view with a clearly defined outcome. |
| Conversations | Can a group have a useful mix of viewpoints without making it harder to participate? | Compare random, stratified and constraint-based assignment in simulations. |
| Experiences | Where do reported opinions overlap, and where do people misjudge the other side? | Compare weighted survey distributions and a published study's reported vs. perceived attitudes. |

## Architecture

```mermaid
flowchart LR
    A[Approved public source] --> B[Validate release and schema]
    B --> C[Select and aggregate]
    C --> D[Disclosure-safe reports and visuals]
    D --> E[Dashboard and product questions]
```

The diagram shows the planned flow. `src/dialogue_lab/` holds analysis code; `data/` documents inputs and houses publishable aggregates; `reports/` holds charts and findings; `app/` holds the dashboard; `tests/` checks calculations and data rules; `docs/` holds methods and product decisions.

## Data, methods and findings

[Source register](data/sources.md) records availability and reuse restrictions. [Ethics and neutrality](docs/ethics.md) defines what stays out of the lab. We will retain question wording, survey timing, weights, response categories and uncertainty where supported. Similar opinion shares do not imply shared reasons. A pattern in online comments cannot establish what a workshop changes. The first chart shows that support for requiring criminal background checks on all gun sales was the more common answer in all five self-reported party categories in the 2024 pre-election survey. It measures one historical item, not current opinion or a shared rationale. [Chart, accessible table and methods](reports/ces-overlap.md). The [first perception-gaps analysis](reports/perception-gaps.md) uses published aggregates to show why guessing a party's average position and guessing the spread of its views are different tasks.

## Roadmap

1. Set up the repository, source rules and learning log.
2. Publish one verified issue-overlap analysis from the Cooperative Election Study.
3. Use CI, the accessible dashboard and a weekly data check that only commits meaningful changes.
4. Work through the [66-task practice backlog](docs/backlog.md) to add perception gaps, workshop cues and simulated matching. Start with the proposed [metrics](docs/metrics.md), [experiment brief](docs/experiment-template.md) and [research worksheets](docs/research-templates.md).

## Contribute

Start with a single product question. Cite new sources, write a test for a changed calculation, and update the method and learning notes. Do not submit raw survey or conversation records, identifiable text, volunteer or participant information, or claims about any organization. See [the first design decision](docs/adr/0001-aggregate-only.md).

## What I learned

A useful product metric starts with a decision and a definition. The first decision here is to publish only what a reader can safely interpret. The [learning log](LEARNING_LOG.md) tracks how each phase changes that understanding.

## Weekly refresh

The [weekly workflow](.github/workflows/refresh.yml) is scheduled to check the approved pinned public file on Mondays at 13:23 UTC; GitHub can start scheduled runs late. It moved from daily to weekly on 2026-12-31 after repeated failures. See the [source register](data/sources.md) for its current status. It does not switch to a new version automatically. Source mismatches fail validation and preserve the published snapshot. Identical outputs leave the Git history and [data changelog](reports/data-changelog.md) alone. To propose another release, review its license, data schema and question wording first.
