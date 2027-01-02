# Admissibility

[README](../README.md) · [Українська](../uk/method/admissibility.md)

Most open-source material written for practitioners answers one question: can I
find this. The work I do answers a second one first: may I collect it, and will
the result survive scrutiny.

The techniques overlap almost entirely. What differs is what is allowed into the
report, and that difference decides whether the work is usable.

<details>
<summary><b>Contents</b></summary>

- [Why the distinction exists](#why-the-distinction-exists)
- [Three questions before collecting](#three-questions-before-collecting)
- [What stays out of a commissioned check](#what-stays-out-of-a-commissioned-check)
- [This standard is stricter than the practice around it](#this-standard-is-stricter-than-the-practice-around-it)
- [Two tracks, kept apart](#two-tracks-kept-apart)
  - [Active methods](#active-methods)
- [What follows from this](#what-follows-from-this)

</details>

## Why the distinction exists

A finding obtained outside the lawful basis of the task is unusable, however
strong it is. It cannot go into a report that may be read by a regulator, a
court or a client's compliance function. Its presence also contaminates
everything around it: a reader who sees one inadmissible item stops trusting
the method behind the rest.

So admissibility is checked before collection begins.

## Three questions before collecting

**On what basis.** What makes this check lawful: a contract, a client mandate, a
compliance obligation, a published journalistic purpose. Volunteer
identification has a basis of another kind: its subject, as defined in
[flow-identification.md](flow-identification.md#b--identification), with the work done for a volunteer project
or solo, with a decision log. It does not make the work a commissioned check,
and the list below does not govern it; that track's limits are set
[separately](#two-tracks-kept-apart). A task without a stated basis is not
started. A check of my own, with no client, has two bases: a training check of a
legal entity in open registries, and a check of the public role of an official
or a PEP from official sources (declarations, registers), without their
private life. Otherwise a person is checked only under a client mandate or on
the volunteer track's basis. A review of open sources to find out whether
that basis exists is not a check of a person: no dossier comes out of it. A
training case of the types in [cases/README.md](../cases/README.md) is not a
check of a person: where its target is a person, that person is me or was made
up for the exercise.

**What is sufficient.** Which specific fact has to be established, and what is
the minimum data that establishes it. Everything beyond that minimum is not
collected, even when it is one click away and would be interesting.

**What is excluded.** Which categories stay out of this particular task
regardless of availability. The list is written down before the work begins,
because in the middle of a search it is tempting to keep whatever has just
turned up.

## What stays out of a commissioned check

This list governs commissioned work: compliance, due diligence, counterparty and
personnel screening, and any other task whose report may be read by a regulator,
a court or a client's compliance function. The boundary moves with the lawful basis, and
the three questions above settle that basis before collection starts.
Documentation carried out on another basis is not governed by this list; for
volunteer identification the limits are set in [flow-identification.md](flow-identification.md#b--identification)
and the [identification checklist](../checklists/identification.md). Where material is intended to
be cited in a commissioned report, the list applies.

**Breach and leak data.** Aggregators of stolen credentials and personal data
are widely used in hobbyist open-source research. They are closed for compliance
and due diligence work: the data is unlawfully obtained, its use is restricted
under data-protection law, and most clients prohibit it outright. A finding
sourced there cannot be cited in a commissioned report, so collecting it serves
no purpose in this work. That includes checking only whether an address appears
in a breach: in commissioned work it is not done for third parties. With the
person's consent, or for addresses on the client's own domain
(an exposure assessment), only whether an address appears in a breach is
checked, and the contents are not collected. The consent allows the check, not
citing it in a commissioned report. In volunteer identification
the fact of a breach may be used, and its contents only to cross-check a lead
found elsewhere, at low confidence at most. Nothing is broken into and leak
datasets themselves are not bought. In volunteer identification, paid and free
services and bots built on them may be used, and their output counts as breach
contents. Services that operate from Russia or Belarus, pass queries to them or
are under Ukrainian (NSDC), EU, UK or US sanctions are not used, paid or free; a service whose operator's
jurisdiction is not established is not paid.

The exception is the [ICIJ offshore leaks database](../registries/international.md#icij-offshore-leaks-database).
Journalists published it, so in commissioned work it gives a lead. What a register
confirms is cited from the register. What a register does not show, such as the
owner of a company in the British Virgin Islands, stays unconfirmed: the report
says so, with the period of the data, and cites ICIJ, never the leaked documents.
Where the client prohibits leak-derived material, there is no exception. The
exception does not cover leak datasets themselves or the services and bots built on them.

> [!CAUTION]
> **Misrepresentation to obtain access.** In commissioned work, registering under
> false particulars to reach a restricted dataset, or circumventing a platform's
> identity verification, converts a research step into a fraudulent one: the data
> obtained cannot be cited in the report, and the method is indefensible. A
> sock-puppet account in volunteer identification has its own bounds, set out in
> flow-identification.md, "Step 2, identification only: Tier 3 and three levels".

**People around the subject.** Relatives, friends and colleagues are not
collected unless they are themselves the subject of the task. A subject's
network is often the easiest route to information about them, and that is why
the boundary has to be set in advance. In PEP screening under a client mandate,
family members and close associates of the PEP are part of the subject of the task, to the extent
of their link to the PEP and their register entries.

**Circumventing access controls.** A login wall, a paywall and a privacy
setting are the holder's decision about who sees the material. Working around
them moves the activity outside open-source collection. A robots directive is
not one of these: under [RFC 9309](https://rfc-editor.org/rfc/rfc9309#section-1) its rules are a request to crawlers, not a
form of access authorization (section 1).

Three boundaries inside this one need drawing, because they are genuinely
close.

*What a recovery form displays is not an access attempt, but it is also not
admissible in a commissioned check.* An account recovery screen shows
masked fragments of a linked phone or address to anyone who reaches it; reading
what the service chooses to display is not circumvention, and no access is
attempted. It is still excluded here, for a different reason: the step touches
the subject's account infrastructure rather than published material, some
platforms notify the holder, and if the subject learns about a check, the check
has in effect contacted them. In identification work I use it, bounded as set out in
[flow-identification.md](flow-identification.md#step-2-identification-only-tier-3-and-three-levels). In a commissioned check I do not.

*Registration is not misrepresentation.* Creating an ordinary account with
truthful particulars, where the platform asks for one to show material it
publishes to any registered user, is not circumvention: the holder set
registration as the condition, and it was met. What is excluded is false
particulars, a false identity, or defeating a verification step the platform
uses to decide who may register.

*Archives are not a workaround, until the holder acts.* A page captured by a
public archive while it was open is a record of what was public at that time,
and consulting it is legitimate; [sources.md](sources.md) requires it. What is
different is material a holder has since withdrawn and asked to have removed, or
content that was never public and reached an archive through someone else's
breach of access. Whether the copy is reachable does not decide it. The test is
whether the original was public when it was taken, and whether the holder has
since acted to withdraw it. Where that is unclear, the item is reported with its archive date
and the uncertainty stated. Two cases differ here. Where the subject removed a
post of their own, the boundary above stands. Where a publisher withdrew a
journalistic article, the withdrawal itself, with the archive date, is a
finding: the article may be mentioned, marked as withdrawn.

**Interaction with the subject.** Contacting a subject, under a pretext or
otherwise, is a different discipline with different rules. Open-source work is
observation of what is already published. Following an account, joining a
group or reacting are not interaction in this sense and are permitted. Their
cost is that they are visible (flow-identification.md, "2a · The subject may
be looking back"). Joining a closed group under
true particulars, where an administrator accepts the request, is the holder's
decision and does not get around a privacy setting. In commissioned work,
joining under a false identity, or answering a group's admission questions
falsely, is misrepresentation to obtain access, above. In volunteer
identification, joining under another identity is observation under a
sock-puppet account, within the bounds in
flow-identification.md, "Step 2, identification only: Tier 3 and three levels".

**Requests to third parties.** In commissioned work, an open request to a
third party (a former employer, a
registrar) under one's own name is permitted within the mandate, and in a
hiring check with the candidate's consent; a request under a false pretext is
misrepresentation.

## This standard is stricter than the practice around it

I say this plainly, because a method document that presents its own standard
as the common practice describes the field wrongly.

In the volunteer work against the aggressor that I have seen, the working norm
was often simpler than anything written here: if a thing could be reached, it
was taken, and it went into the dossier. Questions of basis, proportionality
and admissible origin came up rarely.

I hold commissioned work to the stricter standard for two reasons.

The first is that this standard carries over into paid work. In volunteer
research the absence of a client's basis costs the researcher nothing. In
commissioned work it costs the client, and a method that stops working as soon
as money is involved is of no use there.

The second is that I write the boundary down so that it binds me also on the
days when it is inconvenient.

## Two tracks, kept apart

Commissioned work (compliance, due diligence, reporting for a client), like
identification, uses lawful means only and collects only what concerns the subject of the task. The
list above binds it in full, with the exceptions the list itself names, and nothing
obtained outside that list is cited in a commissioned report.

The two tracks differ in their basis, not only in their material. Most of what
is permitted in volunteer identification does not carry over into commissioned
work: active methods, sock-puppet accounts, breach contents, face search,
third-party bots and services with an unknown operator. A commissioned report
has to stand up before a regulator, a court and the client's compliance, and
what these techniques produce cannot be cited in it: a private client's mandate
gives no basis for them, they affect the rights of the person being checked,
and they undermine the report's legitimacy. The exception is
[archive.today](tools.md#archivetoday), whose operator has not been established: in a
commissioned check it only suggests where to look and does not go into the report as a
source, even though it is a public archive. The exception covers no other service with
an unknown operator. Public Telegram chats are not used
in commissioned work either, except the subject company's own official public
channel (the one its website or register entry links to), which is its publication
in the same way as its website; neither is
tracking a specific person's
transport. In a sanctions check, a vessel's movement history from its AIS
transmissions may be used: the subject there is the vessel and its owners, not
a person's movements. From the aircraft registers, FAA and G-INFO, only the owner
record of an aircraft that concerns the subject of the task is taken, without the
address where the owner is a person; its flights are not tracked. Classifieds and marketplaces
can be taken into a commissioned check only by a separate decision during the
case, within the mandate and recorded in the case notes.

Volunteer identification is a separate track with an approach of its own, which
follows how the investigation develops. Its limits are set in
[flow-identification.md](flow-identification.md#b--identification), in the
[identification checklist](../checklists/identification.md) and for each
project, not by this list.

### Active methods

Active methods here mean only contact with the subject under a cover story; the
two levels before it are set out in
flow-identification.md, "Step 2, identification only: Tier 3 and three levels". They are permitted only in
volunteer identification, on that track's basis, and only against the
adversary's military personnel, officials, participants in its operations, or
a person without rank or office whose activity directly supports the
aggression: financing, supply, recruitment, organisation, propaganda from a
public role with confirmed reach. Never on the strength of citizenship,
nationality or views alone. Only where that participation or activity is
documented: a uniform, a unit, an office, a public role whose reach is
confirmed, or a documented role in financing, supply or recruitment (a
sanctions entry, a court decision, an official investigation). Without that,
there is no contact under a cover story; Tier 3 and a sock-puppet account
follow their usual rules. Never against anyone on
territory controlled by Ukraine. Unless the material establishes that the
person is outside that territory, there is no contact. Working solo, contact
is used only where the person is in the occupied territories, Russia or
Belarus; in any other country only in a team, with the coordinator's approval.
The conversation is kept as text (screenshots); audio and video are not
recorded where the person is in a country that forbids it. Before contact, the
place shown in the material and its date, the subject's recent published
content and, where public, the location of their unit or office are checked;
one old sign is not enough. In the occupied
territories, Ukrainian citizenship or nationality is neither a basis nor a
protection: the basis is only an activity from the list above. Forced work
under occupation, obtaining the occupation authorities' documents or everyday
dealings with them are not such an activity. For a person in the occupied
territories, everything collected before contact goes to the authorities before
any active method. Active methods are a last resort: open sources have been
exhausted, and that is recorded in the case notes.

**Approval before the start.** In a team, the project's coordinator or lead
approves the method before it is used. Working solo, an entry goes into the
decision log before the start: the subject and the basis, why open sources
gave no result, the method, its limits, the exit condition, and where the
result will go. A summary is added when the work ends. Working solo, this is
self-control, not full approval: the entry is made before acting, with its
date and time, and whoever later reviews the case can check it. An entry
made afterwards does not count. A long-term
presence in the subject's environment is only run in a team; it is not run
solo.

**Conditions and caution.** Neither a sock-puppet account nor a cover story
poses as a real person or as a representative of the authorities: the persona is
only ever invented, with no photographs of real people (a generated image or
none). Under a cover story there are no threats, no blackmail and
no provoking the subject into acting. The cover is not kept up with information
or material that benefits the aggressor, with money or with forged documents; if
it cannot be kept up otherwise, the contact is closed. Data of third parties who
responded to a lure is not kept. Tier 3 and everything after it are done with
maximum caution: one's own trace and data are protected with separate accounts
and devices. Before an active method is used, its risk is weighed against the
result it can give.

**Solo, and before the basis is established.** Where the track's basis exists,
identification can be done alone, with a decision log. At the start, the log
records the subject and the track's basis; before an active method, the full
entry above. Before any public naming, the result is handed to a project or
the authorities (flow-identification.md, "B · Identification"). Until the track's
basis is established, only a review of open sources (Tiers 1–2) is done, to
find out whether it exists: no dossier, nothing kept, nothing passed on. If
there is no basis, the review ends there.

**If the cover is blown.** Everything collected is archived before the first
contact. A subject's suspicion gets one attempt at an explanation, prepared in
advance as part of the cover story. If it fails, the contact is closed.
Anything the subject provided after the suspicion arose is marked as less
reliable, and the log records that the subject has been alerted.

The methods themselves are not described here.

## What follows from this

Several standard open-source techniques are available to me only in a narrower
form than they appear in general guides. The narrowing is there to make a
report usable by the people who commission it.

> [!IMPORTANT]
> Where a technique is excluded, the report says what was not done, in the
> limitations section. A reader must be able to see the shape of the search,
> including its deliberate gaps.
