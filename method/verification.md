# Verification

[README](../README.md) · [Українська](../uk/method/verification.md)

These rules apply in both tracks. Where the text says *report*, it means the
[commissioned report](flow-commissioned.md#commissioned-report) and the
[identification dossier](flow-identification.md#identification-dossier) alike.

<details>
<summary><b>Contents</b></summary>

- [The control query](#the-control-query)
- [Probability scale](#probability-scale)
- [Confidence — separate from probability](#confidence--separate-from-probability)
- [Three states of a statement](#three-states-of-a-statement)
- [Two thresholds](#two-thresholds)
- [Key assumptions check](#key-assumptions-check)
- [Limitations of the research](#limitations-of-the-research)

</details>

## The control query

> [!IMPORTANT]
> A nil result means nothing until the query itself is shown to work.

Before recording "nothing found", I run the same search against a subject known
to be in that database. If the control query returns a result, the search works
and the nil on my subject is a finding. If it does not, the search is broken,
and the nil says nothing about the subject's history.

> [!TIP]
> What actually breaks in practice: the transliteration does not match the one the
> database uses; the search demands an exact match and I gave a partial one; a
> date filter cuts off the period; the service is down and answers with an empty
> result set instead of an error.

The control query goes into the report together with its result. Without it, the
line "does not appear on sanctions lists" carries no weight. In the case notes it
is recorded even where individual queries are not
([flow.md](flow.md#rules-that-run-throughout)), and a nil whose control query was
not recorded counts as untested.

**What the control query does not establish.** It tests the service, not the
query string. A database with fuzzy name matching (OFAC's search is the obvious
case) will return the control subject because that name is spelled the way the
database holds it, while the subject in hand returns nothing because the
transliteration does not reach the matching threshold. A working control query
and a nil result on a non-Latin name are compatible, and the nil still means
nothing. Where the search scores names against a threshold, the control query
is still run and the transliteration variants are added to it: the control
query shows the service works, the variants check that the nil does not rest
on one spelling of the name.

It is also unavailable where the database holds no subject known in advance to
be present, or where the search accepts only an exact unique identifier that I
have no valid specimen of. In those cases the nil is recorded as untested, and
that is what the report says.

## Probability scale

Instead of "confirmed / not confirmed", a calibrated scale. I use the wording
from [ICD 203](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf) because it is unambiguous and widely used in analytic products ([references](../references.md#analytic-standards)).

| Term | Range |
|---|---|
| almost certainly | 95–99% |
| very likely | 80–95% |
| likely | 55–80% |
| roughly even chance | 45–55% |
| unlikely | 20–45% |
| very unlikely | 5–20% |
| almost no chance | 1–5% |

An estimate always carries its reasons. "Likely (55–80%)" with nothing behind it
is no better than "probably".

## Confidence — separate from probability

Probability is how likely the statement is to be true. Confidence is how sound
the estimate itself is. These are different quantities and must not be merged.

Confidence follows the authority of the source for *that specific fact*, not
the number of sources.

**High** — the fact comes from the register of record for it, or from several
[independent](sources.md#independent-confirmations) sources that agree. A single extract from the state company
register is high confidence for the fact of registration: that register is
where the fact lives, and a second source could only copy it.

**Moderate** — sources exist, but some are secondary, or discrepancies remain
open, or the register is authoritative for a neighbouring fact rather than this
one.

**Low** — a single source that is not the register of record, unconfirmed, or a
conclusion resting mostly on reasoning rather than data.

Independence matters where no register of record exists. Where one does,
counting sources shows only how widely a record has been copied.

**Breach contents.** In volunteer identification the contents of a breach are
used only to cross-check a lead found elsewhere
([admissibility.md](admissibility.md#what-stays-out-of-a-commissioned-check)).
A claim resting on them carries low confidence at most and is marked with that
origin. A breach does not confirm anything on its own.

A very likely claim held with low confidence is a valid position: the logic
points one way but there is little underneath it. Keeping the two scales
separate is what makes that position possible to state. In the report the
two go into separate sentences, as [ICD 203](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf) requires (D.6.e.(2)(b)): "Very
likely (80–95%)." and then "Confidence: low, because …".

## Three states of a statement

Every line in a report belongs to one of three states, and the state is stated
explicitly.

- **Established fact** — confirmed by the named primary source that holds
  this very fact.
- **A party's assertion** — someone claims this. Who, where and when is
  recorded; the truth of it is not assessed here.
- **Assumption** — my own reasoning. Marked as an assumption even when it looks
  obvious.

Blurring these three is the most common failure in analytic writing. A text
where the line between what is established and what someone said is invisible
cannot be checked, and therefore has no value.

## Two thresholds

The threshold is set by the cost of being wrong.

**Research threshold.** When the goal is to understand the picture, a weight of
indicators works. Three independent and non-generic matches give a working
version to move forward with. What it produces is a candidate or a candidate
set, not an attribution: each candidate carries a probability on the scale
above with its reasons, a confidence level of its own, and the mark
*unattributed*. Further matches raise the probability of a candidate and do not
attribute it ([attribution.md](attribution.md#when-the-identifier-is-not-published)).

**Attribution threshold.** When the output is a link between a specific record
and a specific person, a weight of indicators is not enough. A shared identifier
is required. See attribution.md.

The thresholds differ because the two errors cost differently. Missing a true
match costs time. Attributing a record to the wrong person damages that person's
life and destroys the work.

## Key assumptions check

Before writing a conclusion I list separately what I am taking on trust and what
changes if an assumption is wrong.

Common hidden assumptions: that the account is run by the same person as a year
ago; that the publication date equals the capture date; that identical spelling
of a name means the same individual; that the registry is being updated; that
the absence of a record means the absence of the fact.

An assumption the conclusion depends on, and which cannot be checked, goes into
the limitations section.

## Limitations of the research

A standalone section in every report:

- registries that were unavailable, and why
- data behind a paywall that was not bought
- sources not worked through
- periods for which no data exists
- assumptions that could not be verified

A report without this section reads as exhaustive when it is not. The section
is there for precision.
