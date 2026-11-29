# Verification

## The control query

A nil result means nothing until the query itself is shown to work.

Before recording "nothing found", I run the same search against a subject known
to be in that database. If the control query returns a result, the search works
and the nil on my subject is a finding. If it does not, what I have is a broken
search, not a clean history.

What actually breaks in practice: the transliteration does not match the one the
database uses; the search demands an exact match and I gave a partial one; a
date filter cuts off the period; the service is down and answers with an empty
result set instead of an error.

The control query goes into the report together with its result. Without it, the
line "does not appear on sanctions lists" carries no weight.

## Probability scale

Instead of "confirmed / not confirmed", a calibrated scale. I use the wording
from ICD 203 because it is unambiguous and familiar to anyone who has worked
with analytic products.

| Term | Range |
|---|---|
| almost certainly | 95–99% |
| very likely | 80–95% |
| likely | 55–80% |
| roughly even chance | 45–55% |
| unlikely | 20–45% |
| very unlikely | 5–20% |
| almost certainly not | 1–5% |

An estimate always carries its reasons. "Likely (55–80%)" with nothing behind it
is no better than "probably".

## Confidence — separate from probability

Probability is how likely the statement is to be true. Confidence is how sound
the estimate itself is. These are different quantities and must not be merged.

**High** — several independent sources, consistent with each other, primary.
**Moderate** — sources exist, but some are secondary, or discrepancies remain
open.
**Low** — a single source, unconfirmed, or a conclusion resting mostly on
reasoning rather than data.

"Very likely, low confidence" is a valid position: the logic points one way but
there is little underneath it. Being able to write that sentence matters.

## Three states of a statement

Every line in a report belongs to one of three states, and the state is stated
explicitly.

**Established fact** — confirmed by a named primary source.
**A party's assertion** — someone claims this. Who, where and when is recorded;
the truth of it is not assessed here.
**Assumption** — my own reasoning. Marked as an assumption even when it looks
obvious.

Blurring these three is the most common failure in analytic writing. A text
where the line between what is established and what someone said is invisible
cannot be checked, and therefore has no value.

## Two confidence thresholds

The threshold follows the cost of being wrong, not convenience.

**Research threshold.** When the goal is to understand the picture, a weight of
indicators works. Several weak matches together give a working version to move
forward with.

**Attribution threshold.** When the output is a link between a specific record
and a specific person, a weight of indicators is not enough. A shared identifier
is required. See [attribution.md](attribution.md).

The gap between the thresholds rests on asymmetry: failing to find what is yours
costs time; attributing what is someone else's damages a person's life and
destroys the work.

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

A report without this section reads as exhaustive when it is not. This is not
modesty, it is precision.
