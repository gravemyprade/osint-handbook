# Sources

## Hierarchy

**1. Primary source.** The registry that holds the record. The court decision
itself. The document issued by the authority. The thing that *is* the fact,
rather than an account of it.

**2. Official derivative.** An extract, a certificate, an official publication
built on the primary record. May lag behind the original.

**3. Aggregator.** A service that has collected data from many registries.
Convenient for searching, unsuitable for concluding.

**4. Secondary source.** An article, a publication, a post. A source of a
version, not of a fact.

The rule: an aggregator generates a hypothesis, a primary source closes it. The
citation in the report points at the primary one.

## Why an aggregator is not evidence

An aggregator merges records by an algorithm, and the algorithm usually merges
on the name. For a Ukrainian dataset this produces systematic false links:
identical full names are common, and the aggregator does not warn about it — it
shows one card.

An aggregator does not always say when it last pulled the data, and where it
does, the date is its own, not the register's: OpenSanctions records when its
system saw a change, not when the source published it
([registries/international.md](../registries/international.md)). A record may
be current, or it may reflect the state of two years ago.

## Discrepancies

When sources contradict each other, the discrepancy goes into the report with
both values and both dates. It is not smoothed over by picking the more
plausible one.

The order of work: establish which source is primary; check the dates on both
records; if the discrepancy survives the check against the primary source, carry
it into the report as its own item.

A discrepancy can itself be the finding. Data that diverged at the moment of a
change of ownership, or shortly before a sanctions decision, deserves attention
on its own.

## Assessing source reliability — before the analysis, not after

Before working with material, I assess the material itself:

- who the author is and what is known about them
- when it was published, and whether that matches the date of the event
- whether there is a primary origin, or whether this is a reprint
- what interest the author has in it looking this way
- whether any single element can be checked independently

The output is an estimate on the scale in [verification.md](verification.md),
with reasons. It is written down at the start of the work, not fitted to the
conclusion afterwards.

## Date of checking

Every reference to a source carries the date it was checked. Registries close,
change their access conditions, and start demanding authentication where
yesterday they did not. A source reference without dates contradicts itself.

## Preservation

A page I cite can disappear. Before it goes into a report: save a local copy,
check for an archived version, and where appropriate record the file hash.

For material that may have a legal future this is not enough — there the
chain-of-custody requirements set out in the Berkeley Protocol apply: who
captured the item, when, with what tool, what hash it carries, where the
reference copy is held, and an unbroken record of every hand it passed through.

I have not worked a case under those requirements, and this repository holds no
chain-of-custody procedure. The Protocol is cited here as the standard that
governs such work, not as something I have practised. A case intended for legal
use needs that procedure written and followed first.
