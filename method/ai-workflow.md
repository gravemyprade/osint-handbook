# Working with AI in research

[README](../README.md) · [Українська](../uk/method/ai-workflow.md)

A language model speeds up some stages and ruins others. Below is where the
line runs and the rules I hold it with.

## Where I use it

Structuring material already collected. Translation, and work with sources in
languages I handle less well. Phrasing search queries and transliteration
variants. A draft report from data already in hand. Checking my own reasoning
for hypotheses I have missed.

## Where I do not

> [!CAUTION]
> As a source of facts. As an instrument of attribution. As a substitute for a
> primary source. Every statement that goes into a report has its own source,
> checked by me.

## Why: the mechanics of the error

A language model generates the most probable continuation of a text, not the
true one. When data is missing, it does not report the gap and instead
completes the plausible shape. An invented statutory provision; a non-existent court decision
with a correctly formatted case number; a registry link with a valid URL
structure and a dead identifier.

The danger lies in the plausibility: obvious nonsense is easy to spot, while a
fabricated case number looks exactly like a real one.

A second property: the model adapts to how the question is framed. "Confirm
that X is linked to Y" and "is there a link between X and Y" produce different
answers from the same data. If the query already contains the conclusion, the
model returns it.

## Rules

**A human in the loop on every statement.** The model proposes, I verify
against the primary source. Nothing the model produced enters the report on
the model's word. A statement it proposed enters as an established fact only
once I have found it in the named primary source; otherwise it stays out, or
enters only in one of the other two states in [verification.md](verification.md),
marked as such: as a party's assertion only once I have found who made it,
where and when (the model is not a party); as an assumption only as my own
reasoning, flagged.

**No identifiers in the prompt.** In commissioned work, tax numbers, company registration numbers,
addresses, phone numbers and account identifiers of a case's subjects do not go
to an external service. A local model is not an external service; a service
under a data processing agreement may be used with the client's consent,
recorded in the report. Otherwise the task is reformulated impersonally: only its
structure is described, and the data stays out. In volunteer identification
there is no client. A local model comes first: the data does not leave the
machine, so a name together with an allegation may go into it. Where a local
model will not do, a cloud model may be used: a person's data goes into it only
where the task cannot be done without it, only into a service set not to train
on the user's data, and the case notes record that the data went to the cloud;
a name together with an allegation does not go into it. A cloud model from
Russia or Belarus or under Ukrainian (NSDC), EU, UK or US sanctions (for
example, GigaChat or YandexGPT) is not used.

**Names are the hard case.** A transliteration variant of a subject's name
cannot be generated without the name; neither can a draft report about a named
entity. So in commissioned work the boundary is drawn
differently for names than for identifiers:

- transliteration is done by rule rather than by model wherever the rule is
  known: the standard systems are published, and a table is more reliable than
  a generation anyway
- where a model is used on a name, it is the name alone, never a name together
  with an identifier, a role, an address or an allegation; the name alone does
  not reveal the case
- a draft report is written from anonymised placeholders, with real names
  substituted locally afterwards
- a subject's name goes to an external service only where none of the above
  works, and the report records that it happened

The reason for the asymmetry: a name on its own is weak data and frequently
public. A name attached to a tax number, a role, an address or a suspicion is a
dossier, and in commissioned work sending that outside without the client's consent and a data
processing agreement is an unauthorised disclosure regardless of what the
service does with it.

**Neutral framing.** The prompt does not contain the conclusion I want.

**Disclosure.** The report states at which stages AI was used and what it
produced. The reader is entitled to know where the text comes from.

**A nil is not an answer.** "The model found nothing" does not count as a search
result. A search result is a query against a source, run with a control query.

## What is not here

This is not a guide to automating OSINT and not a prompt collection. Automated
collection without verifying every statement produces a fast report that cannot
be defended, and such a report is not worth writing.
