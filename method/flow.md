# How a case runs

The entry point to the method. The other files in `method/` set out individual
rules; this one shows the order they are applied in, where the decisions are,
and where the two kinds of work this method covers diverge.

Working lists for each track are in `checklists/`:
[identification](../checklists/identification.md),
[person](../checklists/person.md),
[legal entity](../checklists/legal-entity.md). This page is the reasoning
behind their order; they are what gets ticked off during a case.

**How to read this page.** The rules that run throughout and steps 4–7 apply to
both tracks. For commissioned work (compliance, due diligence), read
[A](#a--commissioned-check), steps 1–3 without the parts marked
*identification only*, and the [commissioned report](#commissioned-report).
For volunteer identification, read [B](#b--identification), every step
including [2a](#2a--the-subject-may-be-looking-back), and the
[identification dossier](#identification-dossier).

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

Shared across both: the source hierarchy, the two thresholds,
competing hypotheses, the three states of a statement, the limitations section,
and the three rules below.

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

**Record the state along with the fact.** A register extract is true on a date;
a profile is true at the moment it was read. Every finding carries the time it
was captured and, where the source can disappear, an archived copy. Without
this the report may describe a situation that has since changed.

**Keep a search log.** One line per request: source, query, time, result.
With such a log, "nothing was found" becomes a statement that can be checked.
Without it, the reader has to take that statement on trust. *Not yet kept in full: my
case notes record what was checked, along which axis, in which source, with
what result and date, but not each query separately. A check whose conclusions will be
relied on needs the full record all the same; a quick lookup does not. In
volunteer identification, case notes take its place for now
([templates/case.md](../templates/case.md)), and the same gap applies there.*

---

## The sequence

The work runs in seven steps. Intake (1), discovery from the trace (2) and
records and registries (3) come first; the track decides whether registries
come early or wait for the material to yield a name. At the decision point (4)
the material either attaches to the subject or stays a candidate. A dead end
(5) changes the axis and goes back to steps 1–3. Competing hypotheses (6) and
the assessment (7) close the work. Each track has its own diagram, at the start
of its section: [A · Commissioned check](#a--commissioned-check) and
[B · Identification](#b--identification). When the work stops, and what it
produces then, is set out under [What stops the work](#what-stops-the-work).

---

# Opening

## A · Commissioned check

```mermaid
flowchart TD
    A1([A · Commissioned check]) --> B1{Basis and scope<br/>settled?}
    B1 -- no --> X1[Not taken]
    B1 -- yes --> P1[Prepare]
    P1 --> C1[1 · Intake: what was given]
    C1 --> E1[3 · Records and registries, early]
    E1 --> D1[2 · Discovery within<br/>the admissibility list]
    D1 --> H1{4 · Does it attach<br/>to the subject?}
    H1 -- identifier --> I1[Attribution]
    H1 -- name only --> J1[Candidate set]
    J1 --> F1{5 · Another axis?}
    F1 -- yes, change the axis --> C1
    F1 -- no --> K1
    I1 --> K1{More than one<br/>explanation?}
    K1 -- yes --> L1[6 · Eliminate versions]
    K1 -- no --> M1[7 · Probability and<br/>confidence]
    L1 --> M1
    M1 --> O1([Report to the client])
```

Establishes whether the task is taken at all.

- on what basis this work is lawful
- which specific fact has to be established
- what data is sufficient for that; nothing beyond it is collected
- which categories are excluded regardless of availability
- a deadline matched to the complexity

**Refused:** private curiosity in place of a professional context. A client who
wants attribution and will accept a guess in its place.

The boundary is set by the basis. A client may state wider limits than they
are entitled to, and those wishes do not move it.

## B · Identification

```mermaid
flowchart TD
    A2([B · Identification]) --> B2{Subject and restraint<br/>settled?}
    B2 -- no --> X2[Not taken]
    B2 -- yes --> P2[Prepare]
    P2 --> C2[1 · Intake:<br/>verify the material itself]
    C2 --> D2[2 · Passive techniques: Tiers 1–2<br/>2a · order by exposure]
    D2 --> G2[Tier 3 and sock-puppet account:<br/>queries, observation]
    G2 --> E2[3 · Records and registries, once<br/>the material yields a name or a code]
    E2 --> H2{4 · Does it attach<br/>to the subject?}
    H2 -- identifier --> I2[Attribution]
    H2 -- name or likeness only --> J2[Candidate or set]
    J2 --> F2{5 · Another axis?}
    F2 -- yes, change the axis --> C2
    F2 -- no --> R2{Exhaustion recorded,<br/>a basis, and approval or<br/>a decision-log entry?}
    R2 -- yes --> AM2[Active methods]
    AM2 --> E2
    R2 -- no --> K2
    I2 --> K2{More than one<br/>explanation?}
    K2 -- yes --> L2[6 · Eliminate versions]
    K2 -- no --> M2[7 · Probability and<br/>confidence]
    L2 --> M2
    M2 --> O2([Dossier for the project])
```

There is no client and no mandate. What makes the work legitimate is its
subject and its restraint, and both have to be settled before collection
starts.

- the subject is a person's conduct in an armed aggression, an actor in an
  information operation, or a person without rank or office whose activity
  directly supports the aggression: financing, supply, recruitment,
  organisation, propaganda from a public role with confirmed reach. Citizenship,
  views or statements
  without such activity are not a subject, and neither is a private individual
  or their life
- what specifically is to be established: who, which unit, where, when
- what is not collected: private life, anything concerning minors (a minor who
  came forward as a witness is spoken to only with a parent or guardian
  present, as [sources.md](sources.md) sets out); relatives,
  friends and colleagues are only a route to the subject and are not described
  in the output or published, unless one of them is the channel of the
  activity itself, as below
- where the output goes, and what happens to it afterwards
- whether active methods may be needed, and if so who approves them before
  the start (the project's coordinator or lead, or, working solo, an entry in
  the decision log) and the limits set for them

**Refused:** a request that is personal dislike wearing a public purpose. A
subject who is a private individual. Any task whose output would be published
as a dossier on a private individual.

**For a person without rank or office,** the dossier describes the activity
that supports the aggression and the connections it runs through. Private life
and family stay out of it unless they are a channel of that activity, for
example a company registered to a relative. The dossier contains nothing
concerning minors and goes to the project or the authorities. Such a person
stops being a private individual through that activity, so this dossier does
not break the refusal above.

A member of the military, an official, or a person whose activity directly
supports the aggression is named publicly only once attributed through a shared
identifier, at high confidence and with two
[independent confirmations](sources.md#independent-confirmations), and
only after the material has gone to the project or the authorities.

## Preparation

The target protocol, with its current state of implementation stated
explicitly.

**Isolated environment** — *in use, informally.* A clean environment for the
case: separate browser profile, virtual machine, VPN or proxy, no reuse between
cases and no connection to personal accounts. Set up before the first request
reaches the subject's infrastructure. The practice is in place; what is
missing is a written setup for each case.

**Collection plan** — *not yet standard.* The question broken into
sub-questions, each assigned the sources where its answer could be, before any
searching. At the end it shows which sub-question went unanswered. Without a
plan, all that is left is a general impression of having looked.

---

# Working

## 1 · Intake and verification of the material

*Both tracks. In identification the material is always verified; in a
commissioned check, only where a claim rests on a photograph, a video or a
publication.*

What was given, who gave it, how reliable that source is, and whether a unique
identifier is among it. If there is no identifier, that is recorded at this
step; otherwise it only comes out at the end. A search by name is discovery,
and its output is a candidate set.

**Where the input is a photograph, a video or a publication,** in the cases
named above, the material is verified before any person is looked for.

- origin: where it was first published, by whom, and whether anything earlier
  exists; a reposted frame is not a source
- place: landmarks, terrain, road layout, signage, vegetation; comparison with
  satellite imagery, with imagery from other periods and with street-level
  panoramas
- time: shadows and sun position, weather, state of construction or damage
  visible in other dated material
- integrity: metadata where it survives, signs of editing, whether the frame is
  consistent with the claim attached to it

A claim that fails this step does not proceed. Material that is genuine but
undated is carried forward with the date stated as unestablished.

## 2 · Discovery from the trace

*Both tracks, unevenly. A commissioned check uses Tier 1 and the reading in
Tier 2, within the [admissibility.md](admissibility.md) list. The order by
exposure, Tier 3 and everything after it are identification only.*

Establishes the extent of the public trace, not who the person is.

Passive techniques here are Tiers 1–2: no contact with the subject and no
other identity. Tier 2 can still leave a trace the subject sees
([2a](#2a--the-subject-may-be-looking-back)). Active methods come only
after approval or a decision-log entry
([admissibility.md](admissibility.md#active-methods)).

The entry point is whatever was given: an account, an address, a number. It
may be disposable; it is still connected to the subject by something, and the
work runs from it towards data that is not disposable.

Techniques are spent in order of how loudly they announce themselves. The
reason is in [2a](#2a--the-subject-may-be-looking-back).

**Tier 1 — nothing touches the subject's surface.**

- search operators against indexed content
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
- whether an address is real and in use; in volunteer identification only,
  the fact of a breach, and its contents only to cross-check a lead found
  elsewhere ([admissibility.md](admissibility.md))
- public Telegram chats and channels *(identification only)*, searched by
  handle, number or phrase; username history from third-party services is
  secondary, and from a service that runs on leaked data it is leak content,
  with its bounds; a third-party service is weighed as [sources.md](sources.md)
  sets out
- classifieds and marketplaces *(identification only; into a commissioned check
  only by a separate decision,
  [admissibility.md](admissibility.md#two-tracks-kept-apart))*: a handle,
  number, photo or address from a listing as a lead; writing to the seller is
  already contact (Tier 3 and beyond, below)
- open transport tracking *(identification only; in a commissioned check only a
  vessel's AIS history in a sanctions check,
  [admissibility.md](admissibility.md#two-tracks-kept-apart))* (ADS-B for
  aircraft, AIS for vessels) and number plates in a frame; a plate on its own
  does not name the owner
  ([registries/ukraine-index.md](../registries/ukraine-index.md))
- **face search** *(identification only).* Face search services show where a
  similar face appears. Used only on the subject of the track, never on people
  in their circle, other people in the material or minors, and only to find
  where else the person
  in the material appears. A match is a hypothesis: facial similarity is not an
  identifier ([step 4](#4--decision-point-does-it-attach-to-the-subject)). The
  case notes record the service, the date and the pages found, marked "face
  match, unconfirmed"; other people's faces from the results are not kept.
  The service itself is weighed as [sources.md](sources.md) sets out

**Tier 2 — reading the subject's own surface, leaving a minimal trace.**

- what a disposable account is subscribed to, and who subscribes to it. A main
  account belonging to the same person is a common find, and an overlap between
  two accounts' audiences is a correlation signal in its own right
- likes, reactions and shared groups: a sign of circle and interests, not of a
  connection between two people
- **apps with public profiles** *(identification only)*: fitness trackers,
  dating services. What the profile shows to anyone is read. Where viewing
  requires a profile of one's own, it is already observation under a
  sock-puppet account (Tier 3 and beyond, below). In a dating app a like is
  addressed to a person and opens a conversation, so there it is already
  contact under a cover story; a follow or a reaction on a social network is
  not. No romantic or sexual pretext; any sign of a minor means stop. Routes
  and places from trackers are a sign of routine and location; a home address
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
- metadata of published files, where the platform leaves it intact

**Tier 3 — borderline. Identification track only.**

- **what a recovery form discloses.** Account recovery screens display masked
  fragments of a linked phone number or address: the last digits, the first
  character, the domain. Read across several platforms, these fragments
  intersect and narrow a candidate set.

  Bounded as follows. The form is read, never submitted past the point of
  disclosure; nothing is reset and no access is attempted. Where the service is
  known to notify the account holder, the step is not taken. Excluded from a
  commissioned check: see [admissibility.md](admissibility.md).

  The weak point is the condition itself: platforms differ in when they log or
  notify (some at the moment a hint is displayed, others only when a code is
  requested), and I do not currently establish that per service before using
  the technique. Where the behaviour is not known, the step is taken and the
  risk that the subject is alerted is accepted. Listed under
  [Not yet in this method](#not-yet-in-this-method).

- **lookup by number or handle through services.** A contact lookup by number
  in a messenger, or a bot that searches by number or handle, returns the
  profile or accounts tied to it. The subject may see the query itself. Where
  the service is known to show the subject who looked them up or added them,
  the step is not taken. The exception is a service that notifies only when
  the subject has that service's own bot active: this is rare, and the risk is
  accepted knowingly. A bot that runs on leaked data returns leak content: it
  is used only to cross-check a lead found elsewhere, at low confidence at
  most. What to weigh before using any third-party service is in
  [sources.md](sources.md).

In the identification track, mapping the circle around a subject is a route to
the subject: it produces hypotheses about connections and affiliation, and the
people in it are not described in the output or published. In a commissioned
check it is excluded unless those people are themselves the subject.

**Tier 3 and beyond: three levels.** What goes beyond reading open material
differs in the kind of action: a query to a service, access under another
identity, approaching a person. Each level has its own exposure to the subject.
The levels are:

- **queries to services**: what a recovery form discloses, lookup by number or
  handle. This is Tier 3, with its bounds
- **observation under a sock-puppet account**: reading a closed chat or group
  joined under an identity other than my own, or a profile in an app that is
  visible only with a profile of one's own. Nothing is posted and nothing is
  asked
- **contact under a cover story**: a conversation, a lure, a long-term presence
  in the subject's environment. In this method, only this counts as active
  methods

Active methods come last, once open sources, the records in
[step 3](#3--records-and-registries) included, Tier 3 queries and any
sock-puppet observation are exhausted and that is recorded in the case notes.
The basis, approval before the start, and
what is done when a cover is blown are in
[admissibility.md](admissibility.md#active-methods).

No conclusions are drawn at this step.

## 2a · The subject may be looking back

*Identification only. Assume the subject knows how this is done.*

A person whose conduct makes them worth identifying is often the kind of person
who has been told how identification works. That changes three things.

**Order follows exposure.** Quiet techniques are spent first, and anything that
can produce a notification is last or not at all. The reason is practical
before it is ethical: once the subject knows, everything after that describes
a person who is now performing.

**What announces a researcher:** a platform that shows who viewed a profile;
following, joining, reacting; a recovery form that notifies; repeated access
from one address or one browser fingerprint; a question asked in a group the
subject watches, without another identity (under a sock-puppet account nothing
is asked). None of these is an interaction in the sense
[admissibility.md](admissibility.md) excludes, and all of them are visible. A
question in a group never says who is being looked for.

**A fixed procedure is itself a signature.** A sequence run the same way every
time is recognisable to anyone who has seen it once, and this method is
published. That is a known cost of publishing it: the order here is a default
that can be changed, and where the subject is likely to be aware, it is changed.

**And the material may be placed.** An aware subject can leave a trail intended
to be found: a plausible account, a convenient coincidence, a document that
answers the question too neatly. Evidence that arrives too easily is graded
down, and the hypothesis "this was left for me" belongs in the
list at [hypotheses.md](hypotheses.md) alongside the others.

## 3 · Records and registries

*Both tracks. Which registers depends on the track; the logic is the same.*

**Commissioned check.** How common the name is and how many records exist under
it; sole-proprietor records and their status, where several active records under
one name mean several different people ([attribution.md](attribution.md));
shareholdings, directorships, dates of registration actions; litigation, as a
party or merely mentioned.

**Identification.** Sanctions and wanted registers; published personnel and unit
data; procurement and corporate records where a subject's role connects to one;
the subject's own side's open publications, treated as a party's assertion
rather than as fact.

In a commissioned check this step runs early. It costs minutes, it comes from a
register of record, and it can collapse an entire construction at once. In
identification it comes once the material has yielded a name or a code to
search by, because the input in that track is the material itself.

**How a register's search behaves is part of the register.** Checked against
the Ukrainian sources in [registries/ukraine.md](../registries/ukraine.md), a
multi-word query failed in three different ways on three different sites: one
returned nothing for a two-word name while returning hundreds of thousands for
one word of it; one split the name into words and returned other parties that
carried one of them; one matched the words in the wrong field, returning products whose
titles carried the name of the organisation being searched for. All three look
like answers. A nil looks like an absence and a long list looks like
confirmation.

So: search a multi-word name one distinctive token at a time, use the
structured filters to narrow rather than adding words, and open every hit
before counting it. Where a register offers a party filter that resolves to a
registered entity with its code, the search is run through that filter
instead of the text box.

**Some registers answer, and name the asker.** Access to a register may be
free of charge and still require a qualified electronic signature, which binds
every query to a named person and logs it. In a commissioned check that is
ordinary. In identification it makes the register one of the loudest steps
available. It belongs with the techniques in
[2a](#2a--the-subject-may-be-looking-back) and is not used as a routine step
here.


## 4 · Decision point: does it attach to the subject

The step where the most damage is done.

**Research threshold** — a weight of indicators carries a working version
forward. Three independent and non-generic attributes work here.

**Attribution threshold** — a shared identifier is required. A match on name,
city and year of birth is not an identifier, not even all three together. A
facial likeness is not an identifier either.

Where no identifier is published, the output is a candidate set with its size
stated. That is an acceptable deliverable, and it is delivered as a set
instead of being forced into a false attribution.

In identification a candidate may go to the project as a lead, with its
probability, its confidence and marked unattributed
([attribution.md](attribution.md#in-volunteer-identification)).

## 5 · Dead ends

Reached from the step above, and that is where most dead ends appear: the
candidates exist and nothing available separates them. The line runs out more
often than it closes, and when it does, the next step is decided explicitly;
the work does not just wait.

What changes is the axis of the search; the same data is not pushed harder.
From a person to an object, an event, a place, a document, or the network around
a
confirmed node, whichever of these the existing findings actually support. The
question being answered stays the same; only the route to it changes.

A dead end is recorded as a dead end: which line was tried, against which
sources, and what would reopen it. Without that record, an abandoned line
reappears later as an assumption whose origin nobody remembers.

What does not happen here: lowering the attribution threshold because nothing
else worked.

## 6 · Competing hypotheses

Runs whenever more than one explanation fits, which is most of the time.
Procedure in [hypotheses.md](hypotheses.md).

Versions are eliminated, not confirmed. Evidence consistent with every version
discriminates nothing. If several versions survive, they are reported as
several.

## 7 · Assessment

Probability on the [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf) scale, with reasons. Confidence stated separately,
set by the authority of the source for that specific fact; where no register
of record exists, by independent sources that agree, not by how many copies
of a record there are. Every line marked as an established fact, a party's
assertion, or an assumption.

---

# Output

## Commissioned report

*Commissioned check only.*

Conclusions in the client's format. Discrepancies between sources recorded with
both values and both dates. A date of checking against every source. The limits
of the research as a section of its own. AI involvement disclosed.

## Identification dossier

*Identification only.*

The same evidentiary discipline, and one addition: what is handed over is the
reasoning as well as the conclusion. Each step from the material to the person is
reproducible from the case notes, because the reader of such a dossier has to be
able to take it apart.

The output goes to the project it was made for, or to the authorities; solo
work without a project goes to the authorities. Nothing about a private
individual is published; a member of the military, an official or a person
whose activity directly supports the aggression is named publicly only under
the rule in [B · Identification](#b--identification).

An absence of findings is a result in both tracks, when the extent of the search
is stated.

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

## What stops the work

A stop does not mean the work failed, and it is never left unreported: every
stop produces an output whose extent is stated.

```mermaid
flowchart LR
    S1[The question is answered] --> Z
    S2[What is needed next is an identifier<br/>open sources do not publish] --> Z
    S3[Every axis has been tried<br/>and recorded] --> Z
    S4[The next step would fall outside<br/>admissible collection] --> Z
    S5[The agreed time is spent] --> Z
    Z{{Stop}} --> V[Output, with the extent<br/>of the search stated]
```

Once the question is answered, there is no basis to keep collecting.

## Where this breaks

- a systematically wrong source distorts all the evidence the same way, and
  competing hypotheses will not catch it
- a hypothesis nobody thought of
- an aggregator lagging behind the register, so the multiplicity check reports a
  multiplicity that no longer exists
- the researcher's own trace: where anonymity fails, the subject can learn of
  the check, change behaviour, and from that point the data describes the
  subject's reaction to the check

## Not yet in this method

Named here because a method has to state its own gaps.

- **Capture discipline.** Hash, URL, timestamp, tool and operator recorded at
  the moment of capture, with a reference copy and a log of every transfer. The
  [Berkeley Protocol](https://digitallibrary.un.org/record/3973652) standard; cited in [sources.md](sources.md) but not practised.
- **Two-axis source grading.** Source reliability and information credibility
  graded separately, as in the Admiralty scale. Confidence here is single-axis;
  the target is set in
  [sources.md](sources.md#assessing-a-source--before-the-analysis-not-after).
- **Review by a second person.** No report leaves a serious team until someone
  else has walked the attribution chain. Not available to me, and I say so
  openly.
- **Retention and disposal.** How long collected data is kept, where, and when
  it is destroyed. The admissibility rules govern collection and say nothing
  about what follows, except for breach data and testimony
  ([sources.md](sources.md)).
- **Escalation.** What is done when the work surfaces an imminent risk to life,
  material involving minors, or evidence of a crime. This has to be written
  before it is needed.
- **Graphic material** *(identification).* Limits on exposure, rotation, and what is done
  afterwards. Standard in organisations that document atrocities. Absent here.
- **Per-platform notification behaviour** *(identification).* Before a recovery form is used, the
  service's behaviour should be established on an account of my own: whether a
  hint being displayed is logged, and at what point the holder is told. Until
  then the rule in step 2 covers only services whose behaviour is already known.
- **Decision log and approval of active methods** *(identification).* My
  earlier practice had neither a decision log nor approval of active methods
  before the start: I made those decisions myself. Reviewing my own work showed
  this to be a weakness of the earlier method, so the rule in
  [admissibility.md](admissibility.md#active-methods) is new, and no work has
  been done under it yet.
