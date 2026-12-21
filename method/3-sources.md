# Sources

[README](../README.md) · [Routes](../README.md#two-routes-through-the-method) · [Українська](../uk/method/3-sources.md)

What makes a source worth citing, how far it carries a conclusion, and how it
is recorded. Which sources may be used at all is a separate question, settled
per track: [commissioned/2-what-stays-out.md](../commissioned/2-what-stays-out.md) for commissioned work,
[identification/1-track.md](../identification/1-track.md#b--identification) and the
[identification checklist](../identification/4-checklist.md) for volunteer
identification.

Sections apply to both tracks unless marked *commissioned check only* or
*identification only*, as in [1-flow.md](1-flow.md).

**Contents:** [Hierarchy](#hierarchy) · [Why an aggregator is not evidence](#why-an-aggregator-is-not-evidence) · [Source categories by track](#source-categories-by-track) · [In a commissioned check](../commissioned/3-sources.md) · [In identification](../identification/2-sources.md) · [Independent confirmations](#independent-confirmations) · [Discrepancies](#discrepancies) · [Assessing a source — before the analysis, not after](#assessing-a-source--before-the-analysis-not-after) · [Date of checking](#date-of-checking) · [Preservation](#preservation)

## Hierarchy

**1. Primary source.** Where the fact is held, or where the material first
appeared. In a commissioned check: the registry that holds the record, the
court decision itself, the document as issued by the authority. In
identification: the original file of a photograph or a video, its first
publication, an account as it stood at the moment it was read. Such a source
*is* the fact; the kinds below report it.

**2. Derivative.** Built on the primary source and not the same as it. An
extract, a certificate or an official publication built on a record may lag
behind the original. A repost, a re-upload, a screenshot or a re-encoded copy
carries the content and loses its origin, its date and usually its metadata.

**3. Aggregator.** A service that has compiled data from many sources:
registers, in commissioned work; scraped profiles or leaked databases, in
identification. It helps to find records, but a conclusion does not rest on
it.

**4. Secondary source.** An article, a post, a crowdsourced list, another
researcher's identification. It gives a version of events, which is not yet a
fact.

The rule: an aggregator or a secondary source generates a hypothesis, a primary
source closes it. The citation in the report or the dossier points at the
primary one.

## Why an aggregator is not evidence

An aggregator merges records by an algorithm, and the algorithm usually merges
on the name. For a Ukrainian dataset this produces systematic false links:
identical full names are common, and the aggregator does not warn about it:
it shows one card.

An aggregator does not always say when it last pulled the data, and where it
does, the date is its own, not the register's: OpenSanctions records when its
system saw a change, not when the source published it
([registries/international.md](../registries/international.md)). A record may
be current, or it may reflect the state of two years ago.

*Identification only.* A search service that answers a name or a phone number
from leaked databases is an aggregator built on an unlawfully obtained source,
and it inherits both weaknesses: it merges records on whatever key it has, and
nothing in it traces to a holder who could confirm it. Where its output is used
at all, it is used as breach contents are: only to cross-check a lead found
elsewhere, at low confidence at most
([commissioned/2-what-stays-out.md](../commissioned/2-what-stays-out.md)).
Nothing is broken into, and leak datasets themselves are not bought.

**Third-party services and bots.** Before any third-party lookup service, the
same things are weighed. Where the operator is unknown, the query is assumed
to be stored and possibly passed to third parties, so the service is used with
maximum caution. Services that operate from the aggressor state or pass
queries to it are not used, paid or free: no accounts, no payments and no
commercial aggregators from that state. The exception is that state's official
registers, read without an account or payment, with an entry in the decision
log. A service that notifies the subject
of the check is a noticeable Tier 3 query
([identification/1-track.md](../identification/1-track.md#step-2-identification-only-tier-3-and-three-levels)), not a passive method. Such
services and bots are never tied to the researcher: only a separate working
environment, separate accounts and devices.

## Source categories by track

|  | Commissioned check | Identification |
|---|---|---|
| **Registers of record:** corporate, court, sanctions, procurement, wanted ([registries/ukraine.md](../registries/ukraine.md), [registries/international.md](../registries/international.md#sources-of-record)) | Primary; consulted early | Primary, once the material yields a name or a code; a register that names the asker is a loud step ([1-flow.md](1-flow.md#3--records-and-registries)) |
| **Aggregators of registers** | A direction to look ([registries/international.md](../registries/international.md)) | The same |
| **Photograph, video, post** | Verified where a claim rests on one | Primary is the first publication and the original file; verified before any person is looked for ([1-flow.md](1-flow.md#1--intake-and-verification-of-the-material)) |
| **Accounts and profiles** | Within the [commissioned/2-what-stays-out.md](../commissioned/2-what-stays-out.md) list | Primary for what the account showed when it was read, not for who holds it |
| **Public archives** | A copy captured while the page was public; not material the holder has withdrawn | Also content later withdrawn, if the original was public, with the archive date and the provenance limitation stated |
| **Publications of the subject's own side** | A party's assertion | A party's assertion, including the adversary's official and unit publications, military bloggers, obituaries and award notices |
| **Breach data and services built on it** | Not used, including whether an address appears in a breach | The fact of a breach; its contents only to cross-check a lead found elsewhere, at low confidence at most. Only the record used to cross-check the lead goes into the case notes, with the name of the database and the date; the dataset itself is not kept |
| **Crowdsourced lists, other researchers' identifications** | Secondary | Secondary; never counted as an independent confirmation |
| **Satellite and other dated imagery** | Where a claim about a place rests on it | Primary for the state of a place on the date of capture |
| **Material obtained by active methods** | Not used | Only on the track's basis and with approval before the start; marked separately, [sources in identification](../identification/2-sources.md) |
| **Testimony from a source on our side:** the author of the material, an eyewitness, a victim who came forward | Not yet practised | An open conversation without a cover story, with the source's consent; marked as testimony, [sources in identification](../identification/2-sources.md) |

## In a commissioned check

*Commissioned check only.* Set out in
[commissioned/3-sources.md](../commissioned/3-sources.md).

## In identification

*Identification only.* Set out in
[identification/2-sources.md](../identification/2-sources.md).

## Independent confirmations

Two confirmations are independent when they trace to different primary
sources. They are counted by origin, not by the number of places a claim
appears:

- two reposts of one frame are one confirmation
- two articles citing the same register are one confirmation, and the register
  is that confirmation
- a breach record and a search service built on the same breach are one, and
  neither confirms anything on its own
- two different breaches are not two confirmations, and neither confirms
  anything on its own
- a crowdsourced list and the identification it was copied from are one

A confirmation whose origin cannot be traced is not counted as independent.
This is the count behind the rule of two independent confirmations before a
person is named publicly ([identification/1-track.md](../identification/1-track.md#b--identification)).

## Discrepancies

When sources contradict each other, the discrepancy goes into the report with
both values and both dates. It is not smoothed over by picking the more
plausible one.

The order of work: establish which source is primary; check the dates on both
records; if the discrepancy survives the check against the primary source, carry
it into the report as its own item.

A discrepancy can itself be the finding. Data that diverged at the moment of a
change of ownership, or shortly before a sanctions decision, deserves attention
on its own. In identification the same holds for a date claimed in a
publication that disagrees with the date the material itself supports.

## Assessing a source — before the analysis, not after

Before working with material, I assess the material itself:

- who the author is and what is known about them
- when it was published, and whether that matches the date of the event
- whether there is a primary origin, or whether this is a reprint
- what interest the author has in it looking this way
- whether any single element can be checked independently

The output is an assessment of the source with its reasons. It is written down
at the start of the work, so that it is not adjusted to the conclusion later. It
is not a point
on the probability scale in [2-verification.md](2-verification.md): that scale
grades a statement, and the reliability of a source is a different quantity.

**Two axes (planned).** The reliability of a source and the credibility of a
specific item are to be graded separately, as in the Admiralty scale: a
reliable source can pass on a false item, and an unknown one a true item. Not
yet applied: the assessment is written out in words, and confidence in
[2-verification.md](2-verification.md) stays single-axis. Listed under
[Not yet in this method](1-flow.md#not-yet-in-this-method).

## Date of checking

Every reference to a source carries the date it was checked. Registries close,
change their access conditions, and start demanding authentication where
yesterday they did not. A reference without that date does not show which
state of the source it describes.

## Preservation

A page I cite can disappear. Before it goes into a report: save a local copy,
check for an archived version, and where appropriate record the file hash.

In identification the copy is taken when the item is found, not when the
dossier is written: an account or a post can be gone by then, and a subject who
notices attention removes material first.

For material that may have a legal future this is not enough. There the
[chain-of-custody requirements](../references.md#documentation-and-preservation) set out in the [Berkeley Protocol](https://digitallibrary.un.org/record/3973652) apply: who
captured the item, when, with what tool, what hash it carries, where the
reference copy is held, and an unbroken record of every hand it passed through.

I have not worked a case under those requirements, and this repository holds no
chain-of-custody procedure. The Protocol is cited here as the standard that
governs such work. A case intended for legal use needs that procedure written
and followed first.
