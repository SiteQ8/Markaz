# Corpus

Regulatory corpora published as data. Each dataset exists because the material
was previously readable only by running a tool, which meant nobody could build
on it, cite it, or check it.

## Datasets

| Dataset | Instrument | Records | Formats |
| --- | --- | --- | --- |
| [`kw-nbcc`](kw-nbcc/) | Kuwait National Basic Cybersecurity Controls, NCSC Decision No. 2 of 2026 | 44 controls | JSON, CSV |
| [`kw-corf`](kw-corf/) | CBK Cyber and Operational Resilience Framework v1.0 | 874 controls | JSON, CSV |
| [`kw-crosswalk`](kw-crosswalk/) | Proposed national baseline to CBK mapping, **unreviewed** | 215 candidate pairs | JSON |
| [`kw-lexicon`](kw-lexicon/) | Bilingual security vocabulary from the baseline's parallel text | 44 attested, 228 derived | JSON, CSV |
| [`kw-coverage`](kw-coverage/) | What each half of the baseline contributes in framework terms | 50 CSF references analysed | JSON |

## The provenance rule

A regulatory corpus is only useful if a reader can tell what the regulator wrote
from what the publisher added. Every `kw-nbcc` record splits into two objects:

- `official` holds text quoted from the Annex
- `editorial` holds analysis produced by this centre and carries no official standing

Nothing appears in both. `scripts/validate_corpus.py` fails the release if a
control ever claims a purpose as official and editorial at once, if official
text is missing in either language, or if the parallel Arabic and English arrays
fall out of step.

One invariant is asserted rather than assumed: the Annex prints a purpose for the
main body and not for the Appendix A cloud tables. The corpus therefore expects
exactly 28 official purposes and 16 editorial ones. If that ratio moves, the
corpus has drifted from its source and the build stops.

## The review rule

`kw-crosswalk` is a proposal, not a mapping. Every pair carries `status:
proposed` with a null reviewer, and the validator fails the build if a pair
claims a reviewed status without a named reviewer, if a decision is recorded on
a pair that is still proposed, or if the headline reviewed count disagrees with the
file. The method behind it is validated in
[note 0002](../publications/0002-validated-regulatory-crosswalk/).

## Reproducing

```
node scripts/build_corpus.mjs /path/to/Kuwait-NBCC
python3 scripts/build_crosswalk.py
python3 scripts/build_lexicon.py
python3 scripts/build_coverage.py
python3 scripts/validate_corpus.py
```

## Known limitations

The summary at the head of the CBK framework states 876 controls, while its
pages number 875: 516 in the cyber resilience baselines, 148 in the operational
ones and 211 in the third-party ones. `kw-corf` holds 874 of them.

The missing one is control 3.2.3.1 of the third-party baselines, on page 350. It
is the only control of its area, Documentation and Communication, so the
numbering inside the other areas shows no gap. The count by page is the one kept
in [Sadu](https://github.com/SiteQ8/Sadu) and
[CORF](https://github.com/SiteQ8/CORF). Until that control is added, the dataset
should not be treated as complete.

The derived half of `kw-lexicon` is unreviewed and its validation recovery is
0.808, so roughly one derived entry in five is expected to be wrong. Attested
entries are the regulator's own equivalences and are traceable to a control
identifier.

The `kw-corf` records are English only, because the framework was issued in
English. The `kw-nbcc` records are complete in both languages.

Crosswalk mappings to NIST CSF 2.0 and CIS v8.1 are named as alignment
references by the Decision itself. The ISO/IEC 27001:2022 mapping is added by
this centre as a convenience and has no official standing. A mapping is a
pointer, not an equivalence: holding a certificate against one framework does
not discharge a requirement under another.

## Opening the tables

The CSV files begin with a UTF-8 byte order mark, so Excel opens their Arabic
correctly. A program that reads them should ask for `utf-8-sig`, or the name of
the first column will carry the mark.

## Licence and citation

MIT, consistent with the rest of the centre. Control text remains the work of
its issuing authority and is reproduced for reference. Cite the dataset by its
release tag so a reader can retrieve the exact version you used.
