# Identification

[README](../README.md) · [Українська](../uk/method/flow-identification.md)

Track B of [How a case runs](flow.md): the opening of identification, step 2a,
Tier 3 and the three levels of step 2, and the dossier. The rules that run
throughout, preparation and steps 1–7 are shared with the commissioned check
and stay in flow.md. The route in reading order is in the
[README](../README.md#two-routes-through-the-method); the working list is the
[identification checklist](../checklists/identification.md).

<details>
<summary><b>Contents</b></summary>

- [B · Identification](#b--identification)
- [2a · The subject may be looking back](#2a--the-subject-may-be-looking-back)
- [Step 2, identification only: Tier 3 and three levels](#step-2-identification-only-tier-3-and-three-levels)
- [Identification dossier](#identification-dossier)
- [What the dossier describes: a subject and a group](#what-the-dossier-describes-a-subject-and-a-group)
  - [About the subject](#about-the-subject)
  - [About a group](#about-a-group)

</details>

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
    classDef start fill:#e0e7ff,stroke:#4338ca,color:#111
    classDef decide fill:#fef3c7,stroke:#b45309,color:#111
    classDef stop fill:#fee2e2,stroke:#b91c1c,color:#111
    classDef out fill:#dcfce7,stroke:#15803d,color:#111
    class A2 start
    class B2,H2,F2,R2,K2 decide
    class X2 stop
    class O2 out
```

There is no client and no mandate. What makes the work legitimate is its
subject and its restraint, and both have to be settled before collection
starts.

- the subject is a person's conduct in an armed aggression, an actor in an
  information operation (taking part in running or coordinating its accounts
  or content, as the material establishes), or a person without rank or office whose activity
  directly supports the aggression: financing, supply, recruitment,
  organisation, propaganda from a public role with confirmed reach. Citizenship,
  views or statements
  without such activity are not a subject, and neither is a private individual
  or their life
- what specifically is to be established: who, which unit, where, when; where
  several people run the activity together, also what is described
  [about a group](#about-a-group)
- what is not collected: private life, anything concerning minors (a minor who
  came forward as a witness gives testimony about the subject only with a
  parent or guardian present, as [sources.md](sources.md) sets out; nothing
  about the minor goes into the dossier); relatives,
  friends and colleagues are only a route to the subject and are not described
  in the output or published, unless one of them is the channel of the
  activity itself, as below, or has an established role of their own in it
  ([about a group](#about-a-group))
- where the output goes, and what happens to it afterwards
- whether active methods may be needed, and if so who approves them before
  the start (the project's coordinator or lead, or, working solo, an entry in
  the [decision log](admissibility.md#active-methods)) and the limits set for them

> [!WARNING]
> **Refused:** a request that is personal dislike wearing a public purpose. A
> subject who is a private individual. Any task whose output would be published
> as a dossier on a private individual.

**For a person without rank or office,** the dossier describes the activity
that supports the aggression and the connections it runs through. Private life
and family stay out of it unless they are a channel of that activity, for
example a company registered to a relative. The dossier contains nothing
concerning minors and goes to the project or the authorities. Such a person
stops being a private individual through that activity, so this dossier does
not break the refusal above. Whether the activity is established is decided by
the analyst from the material and the Tier 1–2 review
([admissibility.md](admissibility.md#active-methods)) before the dossier is
started; in a project, the coordinator or lead approves it. The decision is
recorded in the case notes (working solo, in the decision log). Where the
activity is not established, the person is treated as a private individual.

**Where the subject is in the EU,** collection is kept to the activity itself:
posting times as a sign of routine, routes from trackers and face search are
not used.

A member of the military, an official, or a person whose activity directly
supports the aggression is named publicly only once attributed through a shared
identifier, at high confidence and with two
[independent confirmations](sources.md#independent-confirmations), and
only after the material has gone to the project or the authorities. Two more
conditions apply: the recipient has not objected within an agreed period;
and the public text says what was established and from what, with no
legal qualification until one appears in an official decision or notice of
suspicion.

A [description of a group](#about-a-group) without names is also published only
after the material has gone to the project or the authorities: in a small group a
person is recognised by their role, and early publication warns the rest.

---

## 2a · The subject may be looking back

*Identification only. Assume the subject knows how this is done.*

Techniques are spent in order of how loudly they announce themselves.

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

---

## Step 2, identification only: Tier 3 and three levels

*Continues [step 2](flow.md#2--discovery-from-the-trace) of the core after Tier 2.*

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
  [Not yet in this method](flow.md#not-yet-in-this-method).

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

On a candidate found only through a name match, Tier 3 is used only with
services whose notification behaviour is known and does not alert the holder.
The risk accepted above concerns accounts and numbers that came from the
material or are already tied to the activity, not people who may have nothing
to do with it.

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

Active methods come last and only after approval or a decision-log entry
(admissibility.md, "Active methods"): once open sources, the records in
[step 3](flow.md#3--records-and-registries) included, Tier 3 queries and any
sock-puppet observation are exhausted and that is recorded in the case notes.
The basis, approval before the start, and
what is done when a cover is blown are in
admissibility.md, "Active methods".

---

## Identification dossier

*Identification only.*

The same evidentiary discipline, and one addition: what is handed over is the
reasoning as well as the conclusion. Each step from the material to the person is
reproducible from the [case notes](../templates/case.md), because the reader of such a dossier has to be
able to take it apart.

The output goes to the project it was made for, or to the authorities; solo
work without a project goes to the authorities. A handover to the authorities
goes through an official channel, and its fact and date are recorded in the
case notes. When the case is closed, data about third parties (people in the
circle, other faces from face search results, other people's breach records)
is deleted; the case notes keep what was checked and where, so each step can
still be traced. Nothing about a private
individual is published; a member of the military, an official or a person
whose activity directly supports the aggression is named publicly only under
the rule in [B · Identification](#b--identification).

---

## What the dossier describes: a subject and a group

*Identification only.*

The diagram shows what the dossier says about a subject, and what it says about
a group where several people run the activity together. "Results of the case" is
everything collected in it, however it was obtained. An item the material did
not answer stays empty, with a note of whether it was looked for: nothing beyond
the task is collected to fill the diagram in. The working list is step 7a in the
[identification
checklist](../checklists/identification.md#7a-description-subject-and-group).

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 10, 'rankSpacing': 24, 'padding': 5}}}%%
flowchart LR
    S["Results of<br/>the case"] --> P["Information on<br/>the subject"]
    S --> G["Information on<br/>the group"]
    P --> P1["Social media pages"]
    P --> P2["Family ties*"]
    P --> P3["Place of study"]
    P --> P4["Place of residence*"]
    P --> P5["Date of birth and age"]
    P --> P6["Name and aliases"]
    P --> P7["Role in the community"]
    P --> P8["Interests and hobbies"]
    G --> G1["Potential victims"]
    G --> G2["Unlawful activity"]
    G --> G3["Structure and members"]
    G --> G4["Communication channels"]
    G --> G5["History and scale<br/>of activity"]
    G --> G6["Other resources"]
    classDef start fill:#e0e7ff,stroke:#4338ca,color:#111
    classDef cond fill:#fef3c7,stroke:#b45309,color:#111
    class S,P,G start
    class P2,P4 cond
```

\* Only on a condition: family ties, only a relative who is a channel of the
activity; place of residence, the city, without the address unless the address
is itself such a channel.

The other items have limits too. Date of birth, study, city and interests: only
as a feature that separates candidates, or as part of the activity. Members
means roles, with names only after an attribution of their own. Victims means a
category and a scale, not people.

**Every item carries:**

- what was established
- the source and the [date of the check](sources.md#date-of-checking)
- the mark of origin where the method requires one: "obtained under a
  sock-puppet account", "obtained by contact / deception", "testimony"
  ([sources.md](sources.md#in-identification)), a face match, a profile from an
  app ([step 2](flow.md#2--discovery-from-the-trace)), breach contents
  ([verification.md](verification.md#confidence--separate-from-probability))
- the state: [established fact, a party's assertion or assumption](verification.md#three-states-of-a-statement)
- [probability](verification.md#probability-scale) and, separately,
  [confidence](verification.md#confidence--separate-from-probability)

What a subject says in a conversation under a cover story is a party's
assertion. The subject may be mistaken, may lie, or may have guessed who is
asking. It becomes a fact only once the primary source that holds this very fact
confirms it.

### About the subject

**The identifier is not in the diagram, but it comes first in the dossier.** The
rest rests on it: without one this is a description of a candidate, marked
"unattributed, not for publication"
([attribution.md](attribution.md#in-volunteer-identification)). Each account and
alias says what ties it to the subject.

**Role in the community** is the role in the activity: unit, post or function.

**Date of birth, study, city, interests.** They are recorded where they separate
the subject from other candidates, or where they belong to the activity
themselves, such as a military academy. They then stand among the reasons for
the probability. None of them is an identifier, nor are all of them together.
Health, religion and sexual orientation are not interests: they are private
life.

**Family and home address.** A relative is described only where they are
themselves a channel of the activity, for example a company is registered to
them ([B · Identification](#b--identification)), and only once that record is
attributed to that relative ([attribution.md](attribution.md#the-rule)): a
shared surname is not enough. Until then nothing is written about the relative.
A home address, likewise, is recorded only where it is itself a channel of the
activity ([step 2](flow.md#2--discovery-from-the-trace)). The dossier holds
nothing else of private life. It holds nothing about minors, without exception.

### About a group

A group here is several people or accounts that together run an activity that is
a subject of this track: a unit, a network of accounts in an information
operation, a network for financing, supply or recruitment. This does not widen
the subject: shared views, citizenship or subscriptions do not make people a
group.

**First, whether this is one group.** A shared chat, mutual follows or similar
posts show a circle and interests, not a joint activity. What points to one, for
example the same administrators or the same fundraiser, is set against the other
explanations: coincidence, copying, supporters who spread the content on their
own, one person behind all the accounts ([hypotheses.md](hypotheses.md)). The
same administrators do not rule out the last one, so the dossier says how many
people behind the accounts are established, or that this is not established.

**Participant and circle.** Relatives, friends, colleagues and followers are the
circle: only a route to the subject. The line is drawn by the role in the
activity, not by the tie to the subject: a relative or a fellow serviceman can
be a participant too. A participant is a person who, as the material
establishes, personally does what makes a subject under B · Identification: runs
or coordinates accounts or content, finances, supplies, recruits, organises,
spreads propaganda from a public role with confirmed reach. For a member of the
military or an official it is the post or the act the task asks about. The role
is an [established fact](verification.md#three-states-of-a-statement), not a
party's assertion. Membership of a chat, a repost, a single transfer, an
acquaintance or service in the same unit does not give a role by itself.

The decision that a role is established is recorded in the case notes, or,
working solo, in the decision log; in a project the coordinator or lead approves
it. Until then the person stays in the circle and is not in the dossier. People
in the circle are not checked in order to find them a role: the material on the
activity shows it. Separate collection on a person, face search included, starts
only after this decision, within the question of the task and under the same
limits as for a subject.

A participant is described by role, for example "administers the channel" or
"collects the money". A role that is only assumed is recorded as an assumption
and tied to no one.

**A participant's name.** It is in the dossier where that person meets the
definition of a subject in [B · Identification](#b--identification) and is
attributed through an identifier of their own: the attribution of one
participant does not carry over to the others. Until then the description also
leaves out whatever names the person another way: a family tie to the subject, a
personal page, a photograph.

A candidate participant is a person to whom matching features point for a role
already established, with no identifier. They are handed over apart from the
description of the group, under the same rule as a candidate subject
([attribution.md](attribution.md#in-volunteer-identification)). A participant is
named publicly only under the rule in B · Identification.

**Minors.** The ban holds here too: a minor is not described even by role and is
not handed over as a candidate. Where the material shows that a child or a
teenager was drawn into the activity, it is an [escalation](flow.md#escalation).

**Unlawful activity.** The dossier describes what was done and what establishes
it. The word "unlawful" in the diagram names the subject of the track and gives
no legal qualification: the public text carries none until one appears in an
official decision or notice of suspicion ([B ·
Identification](#b--identification)).

**Potential victims** are a category of people and the scale, as far as it can
be seen, with no data on individual victims. The category is named broadly
enough that no person can be recognised from it. A conversation with a victim
who came forward follows [sources.md](sources.md#in-identification); a threat to
life is an [escalation](flow.md#escalation).

**History and scale.** The earliest trace found dates only itself, not the
creation of the group. Scale says what exactly was counted: participants with an
established role, accounts or posts. The number of followers is not the number
of participants.

**Channels and other resources** are accounts, chats, domains, fundraisers,
companies, equipment. They are tied to the group the way an account is tied to a
person: each one says what ties it.
