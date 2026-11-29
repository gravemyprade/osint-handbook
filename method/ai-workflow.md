# Working with AI in research

A language model speeds up some stages and ruins others. Below is where the
line runs and the rules I hold it with.

## Where I use it

Structuring material already collected. Translation, and work with sources in
languages I handle less well. Phrasing search queries and transliteration
variants. A draft report from data already in hand. Checking my own reasoning
for hypotheses I have missed.

## Where I do not

As a source of facts. As an instrument of attribution. As a substitute for a
primary source. Every statement that goes into a report has its own source,
checked by me.

## Why: the mechanics of the error

A language model generates the most probable continuation of a text, not the
true one. When data is missing it does not report the gap — it completes the
plausible shape. An invented statutory provision; a non-existent court decision
with a correctly formatted case number; a registry link with a valid URL
structure and a dead identifier.

The danger lies in the plausibility. Obvious nonsense is visible; a fabricated
case number looks exactly like a real one.

A second property: the model adapts to how the question is framed. "Confirm
that X is linked to Y" and "is there a link between X and Y" produce different
answers from the same data. A query that already contains the conclusion will
get it back.

## Rules

**A human in the loop on every statement.** The model proposes, I verify
against the primary source. Nothing unverified enters the report, in any form,
not even flagged.

**No identifiers in the prompt.** Tax numbers, company registration numbers,
full names of subjects, addresses and phone numbers do not go to an external
service. The task is reformulated impersonally: the structure, not the data.

**Neutral framing.** The prompt does not contain the conclusion I want.

**Disclosure.** The report states at which stages AI was used and what it
produced. The reader is entitled to know where the text comes from.

**A nil is not an answer.** "The model found nothing" is not a search result. A
search result is a query against a source, with a control query.

## What is not here

This is not a guide to automating OSINT and not a prompt collection. Automated
collection without verifying every statement produces a fast report that cannot
be defended — and a report that cannot be defended is not worth writing.
