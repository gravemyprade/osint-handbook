# Competing hypotheses

[README](../README.md) · [Routes](../README.md#two-routes-through-the-method) · [Українська](../uk/method/6-hypotheses.md)

Analysis of Competing Hypotheses (ACH, [Richards Heuer](../references.md#analytic-standards)) is a way of reasoning
that stops you fitting the data to whichever version you liked first.

## The problem it solves

The usual course: a plausible version appears, confirmation is sought, and
confirmation is found. The trouble is that confirmation is found almost always,
for any version. Data that contradicts it is neither sought nor noticed.

ACH inverts the logic: hypotheses are **eliminated** instead of confirmed.
The hypothesis that wins is the one with the least weight of contradiction
against it; the amount of evidence for it does not decide.

## Procedure

**1. List every hypothesis.** Including the weak-looking ones, and always the
null one (coincidence, error, technical artefact). Where the subject may be
aware of the search, also that the material was placed to be found
([identification/1-track.md](../identification/1-track.md#2a--the-subject-may-be-looking-back)). A hypothesis missed
at this step will not appear later.

**2. List every piece of evidence.** Findings, and also significant
absences: what is not there where it should be.

**3. Build the matrix.** Hypotheses as columns, evidence as rows. In each cell:
consistent, inconsistent, neutral.

**4. Read across rows, not down columns.** This step matters most. The question
is not "what supports hypothesis A" but "which piece of evidence discriminates
between the hypotheses". Evidence consistent with every hypothesis has no
diagnostic value, however much of it there is.

**5. Eliminate.** A hypothesis drops out when it is contradicted by evidence
that is reliable, by the assessment in
[3-sources.md](3-sources.md#assessing-a-source--before-the-analysis-not-after), and
discriminates between the hypotheses. Weaker contradictions, from a doubtful
source or from evidence that discriminates little, are weighed: they count
against a hypothesis but do not remove it on their own. Of the hypotheses left,
the one with the least weight of contradiction against it is the most likely. If all but one drop out, that is
the result. If several survive, they survive as several, and the report says
so.

**6. Name what would break the conclusion.** Which finding would overturn the
result. That is the point to test next.

## The matrix

```
                          | H1  | H2  | H3
--------------------------|-----|-----|-----
Evidence 1                |  +  |  +  |  -
Evidence 2                |  +  |  -  |  -
Evidence 3 (absence of X) |  n  |  +  |  +
```

`+` consistent · `-` inconsistent · `n` neutral

A column with a minus in a reliable, discriminating row drops out. Other minuses
are weighed against their column. A row of nothing but pluses is struck
through, because it discriminates nothing.

## How it shows in the work

In a report, ACH appears as a "versions considered" section with the reasons for
eliminating each. The reader sees the conclusion together with what was ruled
out and why. A conclusion without that section cannot be assessed, because there
is no way to tell whether alternatives were considered at all.

## Limits

ACH does not save you from a hypothesis that never occurred to you, or from a
systematically wrong source that distorts all the evidence the same way. It is
a discipline for reasoning and does not replace data.
