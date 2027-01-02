# How a case runs

[README](../README.md) · [Українська](../uk/method/flow.md)

The shared core of the method. The other files in `method/` set out individual
rules; this one shows the order they are applied in, where the decisions are,
and where the two kinds of work this method covers diverge.

Working lists for each track are in `checklists/`:
[identification](../checklists/identification.md),
[person](../checklists/person.md),
[legal entity](../checklists/legal-entity.md). This page is the reasoning
behind their order; they are what gets ticked off during a case.

**How to read this page.** The routes for each track, in reading order, are
in the [README](../README.md#two-routes-through-the-method).

<details>
<summary><b>Contents</b></summary>

- [One method, two contexts](#one-method-two-contexts)
- [Rules that run throughout](#rules-that-run-throughout)
- [The sequence](#the-sequence)
- [Opening](#opening)
  - [A · Commissioned check](#a--commissioned-check)
  - [B · Identification](#b--identification)
  - [Preparation](#preparation)
- [Working](#working)
  - [1 · Intake and verification of the material](#1--intake-and-verification-of-the-material)
  - [2 · Discovery from the trace](#2--discovery-from-the-trace)
  - [2a · The subject may be looking back](#2a--the-subject-may-be-looking-back)
  - [3 · Records and registries](#3--records-and-registries)
  - [4 · Decision point: does it attach to the subject](#4--decision-point-does-it-attach-to-the-subject)
  - [5 · Dead ends](#5--dead-ends)
  - [6 · Competing hypotheses](#6--competing-hypotheses)
  - [7 · Assessment](#7--assessment)
- [Output](#output)
  - [Commissioned report](#commissioned-report)
  - [Identification dossier](#identification-dossier)
  - [Under time pressure](#under-time-pressure)
  - [What stops the work](#what-stops-the-work)
  - [Escalation](#escalation)
  - [Where this breaks](#where-this-breaks)
  - [Not yet in this method](#not-yet-in-this-method)

</details>

---

## One method, two contexts

The analytical logic is shared. What differs is operational: where the task
comes from, what may be collected, and what the output is. The table covers the
main divergences; individual steps below are marked where they apply to one
track only.

|  | Identification | Commissioned check |
|---|---|---|
| **Where the task comes from** | A volunteer project, or a find of my own where the track's basis exists; documentation of aggression | Client mandate, compliance obligation, contract |
| **What is given at the start** | Material or an account: photograph, video, post, username | A name, a registration code, a document |
| **Admissible sources** | Wider than in commissioned work, within the limits in [admissibility.md](admissibility.md#two-tracks-kept-apart); category by category in [sources.md](sources.md#source-categories-by-track) | The [admissibility.md](admissibility.md) list; category by category in [sources.md](sources.md#source-categories-by-track) |
| **What counts as a result** | A person, a unit, a place or a time, or a candidate set with its size | An answer to the client's question, with its limits |
| **Who receives it** | The project the work was done for, or the authorities; solo work without a project goes to the authorities | The client, within the basis |

Shared across both: the [source hierarchy](sources.md#hierarchy), the [two thresholds](verification.md#two-thresholds),
[competing hypotheses](hypotheses.md), the [three states of a statement](verification.md#three-states-of-a-statement), the [limitations section](verification.md#limitations-of-the-research),
and the three rules below.

[↑ Top](#how-a-case-runs)

---

## Rules that run throughout

These are not steps. They apply inside every step that touches a source.

**Validate the search before reading a nil.** A nil result means nothing until
the query is shown to work: the same search is run against a subject known to
be present in that source, at the moment the nil appears, not at the end of the
case. If the control query works, the nil is a finding; if it fails, the
search itself is broken. Where a source scores names against a match threshold, the
control query is still run and the transliteration variants are added to it.

The rule has a limit: it needs a subject known in advance to be present in that
source. A reverse image search, and some of the Tier 1 techniques below, cannot
be tested with a control query. There the nil is recorded as untested, and the
report says so. Set out in [verification.md](verification.md).

**Record the state along with the fact.** A register extract is true [on a date](sources.md#date-of-checking);
a profile is true at the moment it was read. Every finding carries the time it
was captured and, where the source can disappear, an [archived copy](sources.md#preservation). Without
this the report may describe a situation that has since changed.

**Keep a search log.** One line per request: source, query, time, result.
With such a log, "nothing was found" becomes a statement that can be checked.
Without it, the reader has to take that statement on trust. *Not yet kept in full: my
case notes record what was checked, along which axis, in which source, with
what result and date, but not each query separately. A check whose conclusions will be
relied on needs the full record all the same; a quick lookup does not. In
volunteer identification, case notes take its place for now
([templates/case.md](../templates/case.md)), and the same gap applies there.*

[↑ Top](#how-a-case-runs)

---

## The sequence

The work runs in seven steps. [Intake (1)](#1--intake-and-verification-of-the-material), [discovery from the trace (2)](#2--discovery-from-the-trace) and
[records and registries (3)](#3--records-and-registries) come first; the track decides whether registries
come early or wait for the material to yield a name. At the [decision point (4)](#4--decision-point-does-it-attach-to-the-subject)
the material either attaches to the subject or stays a candidate. A [dead end
(5)](#5--dead-ends) changes the axis and goes back to steps 1–3. [Competing hypotheses (6)](#6--competing-hypotheses) and
the [assessment (7)](#7--assessment) close the work. Each track has its own diagram, at the start
of its section: [A · Commissioned check](flow-commissioned.md#a--commissioned-check) and
[B · Identification](flow-identification.md#b--identification). When the work stops, and what it
produces then, is set out under [What stops the work](#what-stops-the-work). Also:
[Under time pressure](#under-time-pressure), [Where this breaks](#where-this-breaks),
[Not yet in this method](#not-yet-in-this-method).

---

# Opening

[↑ Top](#how-a-case-runs)

## A · Commissioned check

The opening of the commissioned track, with its diagram, is in
[flow-commissioned.md](flow-commissioned.md#a--commissioned-check).

[↑ Top](#how-a-case-runs)

## B · Identification

The opening of identification, with its diagram, is in
[flow-identification.md](flow-identification.md#b--identification).

[↑ Top](#how-a-case-runs)

## Preparation

The target protocol, with its current state of implementation stated
explicitly.

**Isolated environment** — *in use, informally.* A clean environment for the
case: separate browser profile, virtual machine, VPN or proxy, no reuse between
cases and no connection to personal accounts. Set up before the first request
reaches the subject's infrastructure. The practice is in place; what is
missing is a written setup for each case.

**Collection plan** — *accepted, not yet used in a case.* The question broken into
sub-questions, each assigned the sources where its answer could be, before any
searching. The plan starts from what is already known, and for each
sub-question it states what answer will count as sufficient; once that answer
is reached, the search on that sub-question stops. At the end it shows which
sub-question went unanswered. Without a plan, all that is left is a general
impression of having looked.

---

# Working

[↑ Top](#how-a-case-runs)

## 1 · Intake and verification of the material

*Both tracks. In identification the material is always verified; in a
commissioned check, only where a claim rests on a photograph, a video or a
publication.*

What was given, who gave it, how reliable that source is, and whether a unique
identifier is in it. If there is no identifier, that is recorded at this
step; otherwise it only comes out at the end. A search by name is discovery,
and its output is a candidate set.

**Where the input is a photograph, a video or a publication,** in the cases
named above, the material is verified before any person is looked for.

- origin: where it was first published, by whom, and whether anything earlier
  exists; a reposted frame is not a source
- place: landmarks, terrain, road layout, signage, vegetation; comparison with
  satellite imagery, with imagery from other periods and with street-level
  panoramas. The search narrows from the country to the region, the
  settlement and only then the point. A place counts as established when at
  least two independent features match it; until then it is a hypothesis
- time: shadows and sun position, weather, state of construction or damage
  visible in other dated material
- integrity: metadata where it survives, signs of editing, whether the frame is
  consistent with the claim attached to it

A claim that fails this step does not proceed. Material that is genuine but
undated is carried forward with the date stated as unestablished.

[↑ Top](#how-a-case-runs)

## 2 · Discovery from the trace

*Both tracks, unevenly. A commissioned check uses Tier 1 and the reading in
Tier 2, within the [admissibility.md](admissibility.md) list. The order by
exposure, Tier 3 and everything after it are identification only.*

Establishes the extent of the public trace, not who the person is.

Passive techniques here are Tiers 1–2: no contact with the subject and no
other identity. Tier 2 can still leave a trace the subject sees
([2a](flow-identification.md#2a--the-subject-may-be-looking-back)). *Identification only:* the order in
which techniques are spent and when active methods come are in
flow-identification.md, "2a · The subject may be looking back" (2a) and
[Tier 3 and three levels](flow-identification.md#step-2-identification-only-tier-3-and-three-levels).

The entry point is whatever was given: an account, an address, a number. It
may be disposable; it is still connected to the subject by something, and the
work runs from it towards data that is not disposable.

**Tier 1 — nothing touches the subject's surface.**

- search operators against indexed content; key queries are run in more than
  one search engine, because indexing, ranking and regional results differ
- archives, caches and search snapshots
- reverse image search, on a fragment of a frame rather than the whole image
- username and pseudonym reuse across platforms
- **username permutation.** A person rarely keeps one exact handle. The same
  name recurs with a digit added, a separator changed, one character
  substituted, a transliteration variant, or a keyboard-adjacent typo that was
  never corrected. Variants are generated and checked in turn; a hit on a
  variant is treated as a hypothesis and does not by itself establish a link
- address permutation on the same principle: the likely forms of an address
  built from a name, each one tested to see whether it exists, and
  only by a means that does not touch the account; testing through a
  platform's registration or recovery form is a Tier 3 step
- whether an address is real and in use; in volunteer identification, the
  fact of a breach, and its contents only to cross-check a lead found
  elsewhere; in a commissioned check only the fact, with the person's consent
  or for addresses on the client's own domain (admissibility.md)
- public Telegram chats and channels *(identification only; in a commissioned
  check only the subject company's own official channel,
  admissibility.md, "Two tracks, kept apart")*, searched by
  handle, number or phrase; username history from third-party services is
  secondary, and from a service that runs on leaked data it is leak content,
  with its bounds; a third-party service is weighed as [sources.md](sources.md)
  sets out
- classifieds and marketplaces *(identification only; into a commissioned check
  only by a separate decision,
  admissibility.md, "Two tracks, kept apart")*: a handle,
  number, photo or address from a listing as a lead; writing to the seller is
  already contact (Tier 3 and beyond, in flow-identification.md, "Step 2, identification only: Tier 3 and three levels")
- open transport tracking *(identification only; in a commissioned check only an
  aircraft's owner record and, in a sanctions check, a vessel's AIS history,
  admissibility.md, "Two tracks, kept apart")* (ADS-B for
  aircraft, AIS for vessels; sources in
  [registries/transport.md](../registries/transport.md)) and number plates in a
  frame; a plate on its own does not name the owner
- **face search** *(identification only; not where the subject is in the EU).*
  Face search services show where a
  similar face appears. Used only on the subject of the track, never on people
  in their circle, other people in the material or minors, and only to find
  where else the person
  in the material appears. A match is a hypothesis: facial similarity is not an
  identifier ([step 4](#4--decision-point-does-it-attach-to-the-subject)). The
  case notes record the service, the date and the pages found, marked "face
  match, unconfirmed"; other people's faces from the results are not kept.
  The service itself is weighed as sources.md sets out

**Tier 2 — reading the subject's own surface, leaving a minimal trace.**

- what a disposable account is subscribed to, and who subscribes to it. A main
  account belonging to the same person is a common find, and an overlap between
  two accounts' audiences is a correlation signal in its own right
- likes, reactions and shared groups: a sign of circle and interests, not of a
  connection between two people
- **apps with public profiles** *(identification only)*: fitness trackers,
  dating services. What the profile shows to anyone is read. Where viewing
  requires a profile of one's own, it is already observation under a
  sock-puppet account (Tier 3 and beyond, in flow-identification.md, "Step 2, identification only: Tier 3 and three levels"). In a dating app a like is
  addressed to a person and opens a conversation, so there it is already
  contact under a cover story; a follow or a reaction on a social network is
  not. No romantic or sexual pretext; any sign of a minor means stop. Routes
  and places from trackers are a sign of routine and location (not used where
  the subject is in the EU); a home address
  and routes are not described in the dossier unless they are a channel of the
  activity. Kept apart, marked "from a public app profile", with the date and
  a screenshot
- comment and reply history rather than posts. Comments are less curated than a
  profile, and they survive in other people's threads after the original is gone
- content reuse: the same photograph, phrase or file appearing under two
  identities
- writing style, dialect markers and keyboard-layout artefacts as correlation
  signals, never as proof
- posting times across a long period, as an indication of time zone and routine
  (not used as a sign of routine where the subject is in the EU)
- metadata of published files, where the platform leaves it intact

**Tier 3 and beyond** *(identification only)*: queries to services, observation
under a sock-puppet account and active methods are set out in
flow-identification.md, "Step 2, identification only: Tier 3 and three levels".

In the identification track, mapping the circle around a subject is a route to
the subject: it produces hypotheses about connections and affiliation, and the
people in it are not described in the output or published. In a commissioned
check it is excluded unless those people are themselves the subject. Where, in
identification, such a person's own role in the activity is established, they are
a participant in a group, described under flow-identification.md, "About a
group".

No conclusions are drawn at this step.

[↑ Top](#how-a-case-runs)

## 2a · The subject may be looking back

*Identification only.* Set out in
[flow-identification.md](flow-identification.md#2a--the-subject-may-be-looking-back).

[↑ Top](#how-a-case-runs)

## 3 · Records and registries

*Both tracks. Which registers depends on the track; the logic is the same.*

**Commissioned check.** For a company: registration data, ownership down to
natural persons, sanctions on the company, its director, founders and beneficial
owners, litigation, procurement and budget payments, debts, insolvency and
debarment. For a person: how common the
name is and how many records exist under it; sanctions; public office; sole-proprietor records and their status, where several active records under
one name almost always mean several different people
([attribution.md](attribution.md));
shareholdings, directorships, dates of registration actions; litigation, as a
party or merely mentioned.

**Identification.** Sanctions and wanted registers; published personnel and unit
data; procurement and corporate records where a subject's role connects to one;
the subject's own side's open publications, treated as a party's assertion
rather than as fact.

Databases: [registries/ukraine.md](../registries/ukraine.md), [registries/international.md](../registries/international.md#sources-of-record), [registries/countries.md](../registries/countries.md).

In a commissioned check this step runs early. It costs minutes, it comes from a
register of record, and it can show at once that a claim does not
match the record, or that a link rests on a name alone. In
identification it comes once the material has yielded a name or a code to
search by, because the input in that track is the material itself.

**How a register's search behaves is part of the register.** Checked against
the Ukrainian sources in registries/ukraine.md, a
multi-word query failed in three different ways on three different sites: one
returned nothing for a two-word name while returning hundreds of thousands for
one word of it (07.12; on 27.12 the new version of that register searched the
words separately); one split the name into words and returned other parties that
carried one of them; one matched the words in the wrong field, returning products whose
titles carried the name of the organisation being searched for. All three look
like answers. A nil looks like an absence and a long list looks like
confirmation.

So: search a multi-word name one distinctive token at a time, use the
structured filters to narrow rather than adding words, and open every hit
before counting it. Where the register supports an exact phrase in quotation
marks, the phrase is used first, with a control query. A nil on the phrase is not
yet a nil: the name may stand in another form in the text, so the single word is
searched next. Where a register offers a party filter that resolves to a
registered entity with its code, the search is run through that filter
instead of the text box.

**Some registers answer, and name the asker.** Access to a register may be
free of charge and still require a qualified electronic signature, which binds
every query to a named person and logs it. In a commissioned check that is
ordinary. In identification it makes the register one of the loudest steps
available. It belongs with the techniques in
[2a](flow-identification.md#2a--the-subject-may-be-looking-back) and is not used as a routine step
here.

[↑ Top](#how-a-case-runs)


## 4 · Decision point: does it attach to the subject

The step where the most damage is done.

**[Research threshold](verification.md#two-thresholds)** — a weight of indicators carries a working version
forward. Three independent and non-generic attributes work here.

**Attribution threshold** — a [shared identifier](attribution.md#the-rule) is required. A match on name,
city and year of birth is not an identifier, not even all three together. A
facial likeness is not an identifier either.

Where no identifier is published, the output is a candidate set with its size
stated. That is an acceptable deliverable, and it is delivered as a set
instead of being forced into a false attribution.

In identification a candidate may go to the project as a lead, with its
probability, its confidence and marked "unattributed, not for publication",
and only to a project that does not publish unattributed persons
(attribution.md, "In volunteer identification").

[↑ Top](#how-a-case-runs)

## 5 · Dead ends

Reached from the step above, and that is where most dead ends appear: the
candidates exist and nothing available separates them. The line runs out more
often than it closes, and when it does, the next step is decided explicitly;
the work does not just wait.

What changes is the axis of the search; the same data is not pushed harder.
From a person to an object, an event, a place, a document, or the network around a
confirmed node, whichever of these the existing findings actually support. The
question being answered stays the same; only the route to it changes.

A dead end is [recorded](../templates/case.md#dead-ends) as a dead end: which line was tried, against which
sources, and what would reopen it. Without that record, an abandoned line
reappears later as an assumption whose origin nobody remembers.

What does not happen here: lowering the attribution threshold because nothing
else worked.

[↑ Top](#how-a-case-runs)

## 6 · Competing hypotheses

Runs whenever more than one explanation fits, which is most of the time.
Procedure in [hypotheses.md](hypotheses.md).

Versions are eliminated, not confirmed. Evidence consistent with every version
discriminates nothing. If several versions survive, they are reported as
several.

[↑ Top](#how-a-case-runs)

## 7 · Assessment

Probability on the [ICD 203](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf) scale ([verification.md](verification.md#probability-scale)), with reasons. [Confidence stated separately](verification.md#confidence--separate-from-probability),
set by the authority of the source for that specific fact; where no register
of record exists, by independent sources that agree, not by how many copies
of a record there are. Every line marked as an [established fact, a party's
assertion, or an assumption](verification.md#three-states-of-a-statement).

---

# Output

[↑ Top](#how-a-case-runs)

## Commissioned report

*Commissioned check only.* Set out in
[flow-commissioned.md](flow-commissioned.md#commissioned-report).

[↑ Top](#how-a-case-runs)

## Identification dossier

*Identification only.* Set out in
[flow-identification.md](flow-identification.md#identification-dossier).

An absence of findings is a result in both tracks, when the extent of the search
is stated.

[↑ Top](#how-a-case-runs)

---

## Under time pressure

Most requests arrive with less time than the full procedure takes. The
procedure scales; three things in it do not.

**Not negotiable at any deadline.** The search is validated before a nil is
reported. The attribution threshold does not move. The limits of what was done
are stated, and stated specifically enough that the reader knows which sources
were not reached.

**Compressed first.** The number of sources swept, the depth of the digital
trace, the formality of the record. The candidate set is not narrowed to fit
the deadline: a candidate not yet checked stays in it, marked as not checked.

**What a short deadline changes in the output** is its scope. The bar for its
conclusions is never lowered to meet a deadline: two hours produce a narrower answer,
checked with the same care. A conclusion that would need another day is
delivered as a candidate set with the work remaining named. That is a usable
result; the step that could break the conclusion is not skipped to reach it
sooner.

[↑ Top](#how-a-case-runs)

## What stops the work

> [!IMPORTANT]
> A stop does not mean the work failed, and it is never left unreported: every
> stop produces an output whose extent is stated.

```mermaid
flowchart LR
    S1[The question is answered] --> Z
    S2[What is needed next is an identifier<br/>open sources do not publish] --> Z
    S3[Every axis has been tried<br/>and recorded] --> Z
    S4[The next step would fall outside<br/>admissible collection] --> Z
    S5[The agreed time is spent] --> Z
    Z{{Stop}} --> V[Output, with the extent<br/>of the search stated]
    classDef stop fill:#fee2e2,stroke:#b91c1c,color:#111
    classDef out fill:#dcfce7,stroke:#15803d,color:#111
    class Z stop
    class V out
```

Once the question is answered, there is no basis to keep collecting.

[↑ Top](#how-a-case-runs)

## Escalation

*Both tracks.*

Escalation applies when a finding goes beyond the task or means a risk to
people: a threat to life, material showing sexual abuse of a minor, signs of a
crime that is not the subject of the task, a leak of the client's or the
project's data, or a source that turns out to be compromised.

1. **Stop.** Collection in that direction stops, and nobody involved is
   contacted. An approved contact already under way is closed as
   [admissibility.md](admissibility.md#active-methods) sets out for a blown
   cover.
2. **Record.** URL, time, screenshot, a local copy and hash, with nothing
   changed. Material showing sexual abuse of a minor is not downloaded,
   screenshotted or saved: only its address is recorded
   ([sources.md](sources.md#preservation)). For a leak of the client's or the
   project's data, only where and when the data appeared is recorded: the
   contents are not copied or screenshotted.
3. **Hand over** to whoever is responsible for the case: in a commissioned
   check, the client's contact named in the agreement; in identification, the
   project's coordinator or lead, or, working solo, the authorities through an
   official channel. Where the finding implicates the client or its contact
   (for example, signs of a crime on their side), it is not handed to them, and
   of this step only what goes to the police or an official channel applies.
   Where there is a direct threat to life, the
   police are called at once on the local emergency number (102 or 112 in
   Ukraine), without waiting for approval. Material showing sexual abuse of a
   minor goes to the cyber police (in Ukraine) or another official channel.
4. **Write it down.** What was found, to whom it went and when, in the case
   notes.
5. **Do not publish,** and do not act further alone until there is a decision.

This is a partial stop: the rest of the work is reported as after any other
stop.

Apart from calling the police where life is directly at risk, the analyst does
not decide alone: the finding is recorded and goes to whoever has the
authority.

[↑ Top](#how-a-case-runs)

## Where this breaks

> [!WARNING]
> - a systematically wrong source distorts all the evidence the same way, and
>   competing hypotheses will not catch it
> - a hypothesis nobody thought of
> - an aggregator lagging behind the register, so the [multiplicity check](attribution.md#sole-proprietors-the-multiplicity-check) reports a
>   multiplicity that no longer exists
> - the researcher's own trace: where anonymity fails, the subject can learn of
>   the check, change behaviour, and from that point the data describes the
>   subject's reaction to the check

[↑ Top](#how-a-case-runs)

## Not yet in this method

Named here because a method has to state its own gaps.

- **Capture discipline.** Hash, URL, timestamp, tool and operator recorded at
  the moment of capture, with a reference copy and a log of every transfer. The
  [standard](../references.md#documentation-and-preservation) is the [Berkeley Protocol](https://digitallibrary.un.org/record/3973652); cited in [sources.md](sources.md), not practised.
- **Two-axis source grading.** Source reliability and information credibility
  graded separately, as in the Admiralty scale. Confidence here is single-axis;
  the target is set in
  sources.md, "Assessing a source — before the analysis, not after".
- **Review by a second person.** No report leaves a serious team until someone
  else has walked the attribution chain. Not available to me, and I say so
  openly.
- **Retention and disposal.** How long collected data is kept, where, and when
  it is destroyed. The admissibility rules govern collection and say nothing
  about what follows, except for breach data and testimony
  (sources.md), third parties' data in identification
  ([flow-identification.md](flow-identification.md#identification-dossier))
  and the written agreement in a commissioned check
  ([flow-commissioned.md](flow-commissioned.md)).
- **Graphic material** *(identification).* Limits on exposure, rotation, and what is done
  afterwards. Standard in organisations that document atrocities. Absent here.
- **Per-platform notification behaviour** *(identification).* Before a recovery form is used, the
  service's behaviour should be established on an account of my own: whether a
  hint being displayed is logged, and at what point the holder is told. Until
  then the rule in [step 2](flow-identification.md#step-2-identification-only-tier-3-and-three-levels) covers only services whose behaviour is already known.
- **Decision log and approval of active methods** *(identification).* My
  earlier practice had neither a decision log nor approval of active methods
  before the start: I made those decisions myself. Reviewing my own work showed
  this to be a weakness of the earlier method, so the rule in
  [admissibility.md](admissibility.md#active-methods) is new, and no work has
  been done under it yet.

[↑ Top](#how-a-case-runs)
