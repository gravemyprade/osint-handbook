# Sources

[README](../README.md) · [Українська](../uk/method/sources.md)

What makes a source worth citing, how far it carries a conclusion, and how it
is recorded. Which sources may be used at all is a separate question, settled
per track: [admissibility.md](admissibility.md) for commissioned work,
[flow-identification.md](flow-identification.md#b--identification) and the
[identification checklist](../checklists/identification.md) for volunteer
identification.

Sections apply to both tracks unless marked *commissioned check only* or
*identification only*, as in [flow.md](flow.md).

<details>
<summary><b>Contents</b></summary>

- [Hierarchy](#hierarchy)
- [Why an aggregator is not evidence](#why-an-aggregator-is-not-evidence)
- [Source categories by track](#source-categories-by-track)
- [In a commissioned check](#in-a-commissioned-check)
- [In identification](#in-identification)
- [Independent confirmations](#independent-confirmations)
- [Discrepancies](#discrepancies)
- [Assessing a source — before the analysis, not after](#assessing-a-source--before-the-analysis-not-after)
- [Date of checking](#date-of-checking)
- [Preservation](#preservation)

</details>

## Hierarchy

**1. Primary source.** Where the fact is held, or where the material first
appeared. In a commissioned check: the registry that holds the record, the
court decision itself, the document as issued by the authority. In
identification: the original file of a photograph or a video, its first
publication, an account as it stood at the moment it was read. Such a source is
the record or the material itself, not a report of it; the kinds below report it.
It proves that the entry was made or the material was published; whether the
content is true is a separate question, above all where the register holds what a
company declared about itself.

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

> [!WARNING]
> An aggregator merges records by an algorithm, and the algorithm usually merges
> on the name. For a Ukrainian dataset this produces systematic false links:
> identical full names are common, and the aggregator does not warn about it:
> it shows one card.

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
([admissibility.md](admissibility.md#what-stays-out-of-a-commissioned-check)).
Nothing is broken into and leak datasets themselves are not bought; paid and
free services and bots built on them may be used. Services that operate from
Russia or Belarus, pass queries to them or are under Ukrainian (NSDC), EU, UK or
US sanctions are not used,
paid or free; a service whose operator's jurisdiction is not established is
not paid.

**Third-party services and bots.** Before any third-party lookup service, the
same things are weighed. Where the operator is unknown, the query is assumed
to be stored and possibly passed to third parties, so the service is used with
maximum caution. Registers, lookup services and bots from Russia, Belarus or
under Ukrainian (NSDC), EU, UK or US sanctions fall into three tiers:

- **State registers of Russia and Belarus** may be read as a primary source,
  without an account or payment.
- **Commercial aggregators** from Russia or Belarus or under these sanctions: no
  payments and no accounts. Their open free pages serve only as a lead; the
  report cites the state register.
- **Services built on leaked data:** none from Russia or Belarus, passing
  queries there or under these sanctions, paid or free, as set out above.

Any other lookup service or bot that operates from Russia or Belarus, passes
queries to them or is under these sanctions: no payments and no accounts. Its sites
may be read and searched without signing in, for example a reverse image
search in Yandex. What the subject's own side publishes is read as the table
below sets out. A service that notifies the subject of the check is a
noticeable Tier 3 query
([flow-identification.md](flow-identification.md#step-2-identification-only-tier-3-and-three-levels)), not a passive method. Such
services and bots are not tied to the researcher: only a separate working
environment, separate accounts and devices; a payment can still create such a
link, and this limit is weighed before a service is paid.

## Source categories by track

|  | Commissioned check | Identification |
|---|---|---|
| **Registers of record:** corporate, court, sanctions, procurement, wanted ([registries/ukraine.md](../registries/ukraine.md), [registries/international.md](../registries/international.md#sources-of-record), [registries/countries.md](../registries/countries.md)) | Primary; consulted early | Primary, once the material yields a name or a code; a register that names the asker is a loud step ([flow.md](flow.md#3--records-and-registries)) |
| **Aggregators of registers** | A direction to look ([registries/ukraine.md](../registries/ukraine.md#aggregators), [registries/international.md](../registries/international.md#aggregators)) | The same |
| **Photograph, video, post** | Verified where a claim rests on one | Primary is the first publication and the original file; verified before any person is looked for ([flow.md](flow.md#1--intake-and-verification-of-the-material)) |
| **Accounts and profiles** | Within the [admissibility.md](admissibility.md) list | Primary for what the account showed when it was read, not for who holds it |
| **Public archives** | A copy captured while the page was public; not material the holder has withdrawn, except a withdrawn journalistic article, mentioned with its archive date and marked withdrawn | Also content later withdrawn, if the original was public, with the archive date and the provenance limitation stated |
| **Publications of the subject's own side** | A party's assertion | A party's assertion, including the adversary's official and unit publications, military bloggers, obituaries and award notices |
| **Breach data and services built on it** | Not used, including whether a third party's address appears in a breach; with the person's consent, or for addresses on the client's own domain, only whether an address appears, not cited in the report. The exception is the ICIJ database, as a lead ([admissibility.md](admissibility.md#what-stays-out-of-a-commissioned-check)) | The fact of a breach; its contents only to cross-check a lead found elsewhere, at low confidence at most. Only the record used to cross-check the lead goes into the case notes, with the name of the database and the date; the dataset itself is not kept |
| **Crowdsourced lists, other researchers' identifications** | Secondary | Secondary; never counted as an independent confirmation |
| **Satellite and other dated imagery** | Where a claim about a place rests on it | Primary for the state of a place on the date of capture |
| **Material obtained by active methods** | Not used | Only on the track's basis and with approval before the start; marked separately, [below](#in-identification) |
| **Testimony from a source on our side:** the author of the material, an eyewitness, a victim who came forward | Not yet practised | An open conversation without a cover story, with the source's consent; marked as testimony, [below](#in-identification) |

## In a commissioned check

*Commissioned check only.*

The register is the primary source and the starting point. It is consulted
early because it costs minutes and can show at once that a claim does not
match the record, or that a link rests on a name alone
([flow.md](flow.md#3--records-and-registries)). An extract is an official
derivative and carries the date it was issued.

Aggregators of registers and their licence terms are described in
[registries/ukraine.md](../registries/ukraine.md#aggregators) and
[registries/international.md](../registries/international.md#aggregators). What may not be
collected at all is set out in [admissibility.md](admissibility.md) and is not
repeated here. Everything cited in the report traces to a source that list
allows.

## In identification

*Identification only.*

The input is material, not a name, so the first primary source is the material
itself, and a register comes in only once the material has yielded something
to search by.

**The material.** The first publication and the original file outrank every
copy. A repost dates only the repost. Where only copies survive, the origin is
recorded as unestablished, not inferred from the earliest copy found.

**Accounts.** A profile is primary for what it showed when it was read, and
only for that. Who holds it is decided under
[attribution.md](attribution.md); the page itself does not establish it. It is
captured at once: a subject who notices attention deletes.

**Withdrawn archives.** Content that was public and was later removed may be
used, with the archive date and the fact of withdrawal stated. Content that was
never public and reached an archive through someone else's breach is breach
data.

**The adversary's side.** Official statements, unit pages, military bloggers,
obituaries, award notices, local press: each is a party's assertion. It is
primary evidence that the claim was made, and when, not that it is true. It may
also have been placed to be found
([flow-identification.md](flow-identification.md#2a--the-subject-may-be-looking-back)).

**Crowdsourced lists and other researchers' identifications.** Secondary,
however often repeated. They point to a line of work but do not count as a
confirmation, and a conclusion is not built on another person's unverified
conclusion.

**Imagery.** Satellite and other dated imagery is primary for the state of a
place on the date of capture. The date of capture is not the date of
publication, and the two are recorded separately.

**Material obtained by active methods.** Used only on the track's basis and
after approval, or an entry in the decision log, before the start
([admissibility.md](admissibility.md#active-methods)). Every entity obtained
through contact is marked explicitly as "obtained by contact / deception" and
kept apart from what was collected by observation, including in the case notes
and in the link graph (Maltego). Material from observation under a sock-puppet
account is marked the same way, as "obtained under a sock-puppet account".
Anything the subject provided after the cover raised suspicion is marked as
less reliable. The evidential weight of such material for a court or a
newsroom may be lower. The methods themselves are not described here.

**Testimony from a source on our side.** The author of the material, an
eyewitness or a victim who came forward is spoken to openly, without a cover
story. The person knows that what they say is recorded, and why. The result
often goes back to the victim, so that they understand how it happened. A
separate secure channel is usually not needed; the person gets advice on what to
do next straight away. Follow-up questions about the details of the event are
acceptable where they give leads, but without pressure. That applies to fraud,
a fake recruiter and similar cases. A victim of a violent crime (violence,
torture, sexual violence) is a different case: only what they tell of their
own accord is recorded, there are no follow-up questions about the details,
and they are directed to the authorities or a specialised organisation; where
the case has gone to the authorities, the result is not returned to the victim. Only what the task needs
is collected about the victim. A minor is spoken to only with a parent or
guardian present. Older people are especially vulnerable to manipulation and
blackmail, so a conversation with them needs particular care. The source is not
disclosed without need: in the report it is anonymised, and its data is kept
apart and encrypted and deleted once the case is closed; if the case has gone to
the authorities, one's own copy is deleted after the handover. There is no open
conversation with the subject: open contact with the aggressor is impossible and
dangerous for the researcher. What is said is marked as "testimony" and is
confirmed by other data before any conclusion: testimony on its own does not
carry a conclusion.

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
person is named publicly ([flow-identification.md](flow-identification.md#b--identification)).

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
on the probability scale in [verification.md](verification.md): that scale
grades a statement, and the reliability of a source is a different quantity.

**Two axes (planned).** The reliability of a source and the credibility of a
specific item are to be graded separately, as in the Admiralty scale: a
reliable source can pass on a false item, and an unknown one a true item. Not
yet applied: the assessment is written out in words, and confidence in
verification.md stays single-axis. Listed under
[Not yet in this method](flow.md#not-yet-in-this-method).

## Date of checking

> [!IMPORTANT]
> Every reference to a source carries the date it was checked. Registries close,
> change their access conditions, and start demanding authentication where
> yesterday they did not. A reference without that date does not show which
> state of the source it describes.

## Preservation

A page I cite can disappear. Before it goes into a report: save a local copy,
check for an archived version, and where appropriate record the file hash.

In identification the copy is taken when the item is found, not when the
dossier is written: an account or a post can be gone by then, and a subject who
notices attention removes material first.

Material showing sexual abuse of a minor is not saved: its location is
recorded and reported through an official channel.

For material that may have a legal future this is not enough. There the
[chain-of-custody requirements](../references.md#documentation-and-preservation) set out in the [Berkeley Protocol](https://digitallibrary.un.org/record/3973652) apply: who
captured the item, when, with what tool, what hash it carries, where the
reference copy is held, and an unbroken record of every hand it passed through.

I have not worked a case under those requirements, and this repository holds no
chain-of-custody procedure. The Protocol is cited here as the standard that
governs such work. A case intended for legal use needs that procedure written
and followed first.
