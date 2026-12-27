# Workshop cue source: license and privacy review

Checked 2026-12-27. **Chosen as the candidate source:** ConvoKit's Stanford Politeness Corpus (Wikipedia). **Not cleared for use.** No corpus file has been downloaded, and the lab holds none of its text.

## What it is

Requests from Wikipedia editors' talk pages, with politeness ratings from Mechanical Turk annotators. The [ConvoKit page][page] lists 4,353 utterances. Source paper: Danescu-Niculescu-Mizil, Sudhof, Jurafsky, Leskovec and Potts, *A Computational Approach to Politeness with Application to Social Factors*, ACL 2013.

## Version and license

| Item | What we found |
|---|---|
| Package | `wikipedia-politeness-corpus`, listed as version 1 in ConvoKit's [download configuration][config] |
| File date | The [package file][package] reported "last modified" 23 April 2020 (headers only; not downloaded) |
| Package license | The corpus page says [CC BY 4.0][by] |
| Underlying text | Talk-page comments are Wikipedia contributions. Wikimedia's [terms][terms] license contributed text under [CC BY-SA][bysa], with attribution and share-alike conditions |

**Open rights question.** A CC BY label on the package and CC BY-SA terms on the source text do not obviously agree. We have not checked which CC BY-SA version covered these comments when they were written, or whether another permission applies. Treat the text as needing CC BY-SA attribution and share-alike until someone qualified says otherwise.

## Privacy review

- The ConvoKit page lists a `speaker` (author) field and the full request text for each utterance.
- The [original release notes][legacy] describe Wikipedia usernames, annotator IDs and a list of administrators. We have not inspected whether the ConvoKit package keeps all of these.
- Removing the name fields would not make the text anonymous. A sentence from a public talk page can be searched and traced to its author, and may name other people.
- **Result: this is personal data for the lab's purposes.** It does not meet the public-aggregate-only rule as distributed.

## What is and isn't allowed now

- Allowed: cite the paper and this page, write a cue rubric in our own words, and test code on invented strings marked as test fixtures.
- Not allowed: download into the repository, publish quotations or examples, publish usernames or per-message scores, or train on the text.

## To clear the gate

1. Resolve the license question for the underlying text.
2. Approve a written handling plan: processing outside the repository, identity fields dropped, text never stored or published, only disclosure-safe counts kept.
3. Decide whether aggregate cue counts from personal text are acceptable under the [ethics note](ethics.md) at all.

Even if cleared, a politeness rating is one annotator judgment about a request. It is not a measure of constructive dialogue or of whether a conversation derails.

[page]: https://convokit.cornell.edu/documentation/wiki_politeness.html
[config]: https://raw.githubusercontent.com/CornellNLP/ConvoKit/master/download_config.json
[package]: https://zissou.infosci.cornell.edu/convokit/datasets/wikipedia-politeness-corpus/wikipedia-politeness-corpus.zip
[legacy]: https://www.cs.cornell.edu/~cristian/Politeness_files/Readme.txt
[by]: https://creativecommons.org/licenses/by/4.0/
[bysa]: https://creativecommons.org/licenses/by-sa/4.0/
[terms]: https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use
