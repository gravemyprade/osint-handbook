# Attribution

[README](../README.md) · [Українська](../uk/method/attribution.md)

Attribution is the act of tying a record, an account or an action to a specific
person. It is where the most damage gets done, and the only place where I hold
the strictest threshold.

Separating records that share a name (entity disambiguation) is most of the
work this file describes. What follows is the tests I apply, in the order I
apply them, and the point at which each of them stops being reliable.

**A source may grade its own aliases, and the grading is evidence.** The UN
consolidated list separates a *good quality* alias, sufficient on its own for
a positive identification, from a *low quality* one that is probably not; OFAC marks
each alias `strong` or `weak`. Where a source makes that distinction, the
report keeps it: a match on a weak alias is a
lead, a match on a strong one is closer to an identifier. Where a source makes
no such distinction, every alias is treated as the weak kind.

<details>
<summary><b>Contents</b></summary>

- [The rule](#the-rule)
- [The three-match rule — and why it is incomplete](#the-three-match-rule--and-why-it-is-incomplete)
- [When the identifier is not published](#when-the-identifier-is-not-published)
- [In volunteer identification](#in-volunteer-identification)
- [Sole proprietors: the multiplicity check](#sole-proprietors-the-multiplicity-check)
- [The 50 percent rule in sanctions screening](#the-50-percent-rule-in-sanctions-screening)
- [What to record for each attribution](#what-to-record-for-each-attribution)
- [The boundary](#the-boundary)

</details>

## The rule

> [!IMPORTANT]
> No attribution without a shared identifier.

A matching name, city or year of birth is not an identifier. The three together
are not an identifier either, however convincing the combination looks.

An identifier is something unique by design, and it identifies one thing. A
person's tax number or document number identifies the person. A company
registration number identifies the company, a registry entry number the record
and a case number the case; they reach a person only through a document that
carries an identifier of that person. An email address or a phone number
identifies a person only when two independent sources tie it to the same person
for the same period: operators reissue numbers, and a shared mailbox belongs to
an organisation.

An identifier taken only from breach contents does not attribute, and two different breaches
are not counted as independent sources
([sources.md](sources.md#independent-confirmations)).

## The three-match rule — and why it is incomplete

A common working rule: three independent matching attributes give a workable
attribution. Here they give a working version, not an attribution, and only
with two caveats.

The attributes must be **independent**. City, region and postcode are one
attribute written three times.

The attributes must be **non-generic**. Three matches on common characteristics
across a large population produce many false pairs. That is a consequence of
sample size, not of weak evidence.

So I apply the three-match rule at the research threshold. At the attribution
threshold, only an identifier will do.

## When the identifier is not published

In Ukrainian open sources the tax number of a natural person is generally not
published: not in the company register, not in most court decisions. The NSDC
sanctions register carries it only where it is known
([registries/ukraine.md](../registries/ukraine.md)). Where the number is there,
it gives a route to attribution; where it is not, the register does not help.
Applied naively, the rule above would make attribution impossible in the
jurisdiction I work in most.

The resolution is that searching by name is **discovery**, not attribution. A
name search produces a candidate set. Every record in it stays marked
unattributed, and the report presents it as a candidate set, with its size.

What converts a candidate into an attribution without a published tax number:

- a registry entry number or company registration number that ties the record to
  a document which itself carries an identifier of the subject as defined in
  [the rule](#the-rule)
- a court document that carries identifying particulars the public summary omits

A convergence of non-generic attributes that are independent of each other
(registered address, activity, dates of registration actions, a role and a date
in ownership or corporate filings that match an independently established fact)
is not on this list, however improbable it is. It raises the probability of a candidate and is
reported as such, with reasons; the candidate stays unattributed.

Where none of this is available, the output is a candidate set and a stated
limit, with no person named. That output is an acceptable deliverable, and a false
attribution is unacceptable.

## In volunteer identification

The rule holds in both tracks. What the volunteer track changes is what may be
done with a candidate before it is attributed.

A match on name, city and year of birth makes a candidate. The candidate
carries a probability from the scale in
[verification.md](verification.md), with its reasons, and a confidence level of
its own. The probability follows how common the name is where it was found:
the same three matches mean less in a large city than in a small one.

That is enough to keep working the line, or to hand the candidate to the
project as a lead. Either way it stays marked unattributed. It goes to the
project marked "unattributed, not for publication", and only to a project that
does not publish unattributed persons.

A member of the military, an official or a person whose activity directly
supports the aggression is named publicly only under the rule in
[flow-identification.md](flow-identification.md#b--identification): a shared identifier is necessary there,
not sufficient.

## Sole proprietors: the multiplicity check

A worked example of a formal match being broken by a structural check.

In practice, the Ukrainian state register shows one active sole-proprietor
record per natural person, tied to their tax number; as a rule, a new record
appears only after the previous one is terminated.

Hence the check: if several **active** sole-proprietor records exist under one
full name, they almost always belong to different people who share that name,
and not to one person with several businesses.

How to use it: having found an aggregator linking a person to a string of
companies on a name match, look up every sole-proprietor record under that name
in the state registry, with its status. Several active ones almost always mean
the aggregator has merged different people, and then every link built on the name
alone loses its support. Such a link goes back to unattributed; it is not shown
to be false, and one of the companies may still be the subject's.

The check is cheap, takes minutes, and shows which links rest on nothing but a
name.

**Where the check fails.**

It is one-directional. Several active records are a strong sign of several
people, but not proof: one record per person is the register's practice and not a
guarantee. A *single* active record proves nothing about whose it is: the
subject may never have registered as a sole proprietor at all, and the one
record found may belong to a namesake. The inverse reading ("one record,
therefore it is the subject") is the error
this check is supposed to prevent, and the check would then lend that error its
own weight.

It must be run against the state register, not an aggregator. The search there
needs a qualified electronic signature, and every query is tied to the person who
runs it
([registries/ukraine.md](../registries/ukraine.md#usr--unified-state-register-of-legal-entities-sole-proprietors-and-public-formations)),
so in identification this is a loud step and not a routine one
([flow.md](flow.md#3--records-and-registries)): without it the multiplicity is
recorded as not checked. Aggregators update
with a lag, so two records can both show as active when one was terminated and
the change has not propagated. On stale data the check then reports a
multiplicity that does not exist.

It is not absolute. A double registration of one person cannot be ruled out, so
several active records are compared with each other: registration date, place,
activity codes. If the records match in everything except the record number, this
may be a duplicate of one person, and the conclusion that there are several
people is withdrawn. Such a match does not prove one person either; that takes a
shared identifier.

It points only to there being several people. It does not show which record
belongs to the person in question; that still requires an identifier.

## The 50 percent rule in sanctions screening

A special case where attribution carries legal consequences.

Under [OFAC's rule](https://www.govinfo.gov/content/pkg/FR-2014-08-14/pdf/2014-19252.pdf), an entity owned 50 percent or more, in the aggregate, by
blocked persons is itself blocked, even if it appears on no list. In the
aggregate means the stakes of several blocked owners are added together.

Ownership also counts when it is indirect, and the stakes are not multiplied.
Under [OFAC FAQ 401](https://ofac.treasury.gov/faqs/401), an entity owned 50
percent or more by blocked persons is itself blocked, and its whole stake in the
next entity counts: X holds 50 percent of A, A holds 50 percent of B, so B is
blocked, although the product of the stakes is 25 percent. A stake held through
an entity in which blocked persons have less than 50 percent does not count at
all. So the test is run level by level, from the blocked person down.

The practical consequence: checking a company name against a sanctions list is
not sufficient. Ownership has to be unwound and the owners checked.

Under OFAC, a stake below 50 percent creates no automatic block, and control by
other means (management, veto rights, de facto influence) is recorded as a risk,
not as a fact of blocking. In the EU and the UK, control is a ground of its own:
an entity that a listed person controls can be covered even below the ownership
threshold ([11623/24](https://data.consilium.europa.eu/doc/document/ST-11623-2024-INIT/en/pdf), paragraphs 64 and 65; [regulation 7](https://www.legislation.gov.uk/uksi/2019/855/regulation/7)).
There, control is assessed and reported as a separate finding.

**The threshold is not the same across regimes, and they must not be merged.**
[OFAC's rule](https://www.govinfo.gov/content/pkg/FR-2014-08-14/pdf/2014-19252.pdf) is 50 percent or more, in the aggregate. The EU's is now the same:
the Council's best-practices guidance, updated on 3 July 2024 ([document
11623/24](https://data.consilium.europa.eu/doc/document/ST-11623-2024-INIT/en/pdf), paragraph 63), names "the possession of 50% or more of the
proprietary rights of an entity or having majority interest in it", and the
aggregated ownership of the entity should "also be taken into account". In the
EU this is a presumption that can be rebutted case by case (paragraph 66). The
guidance is not binding, and before July 2024 it read "more than 50%"; a
screening record older than that may reflect the old test.

The UK differs in two places. Its ownership limb is worded as *more than* 50
percent, which excludes an exact half. And under the UK's [Russia regulations](https://www.legislation.gov.uk/uksi/2019/855/regulation/7)
OFSI "would not aggregate different designated persons' shareholdings in a
company, unless, for example," the persons hold them under a joint arrangement
or one controls the other's rights ([UK financial sanctions FAQ 4](https://www.gov.uk/government/publications/uk-financial-sanctions-faqs/uk-financial-sanctions-faqs), page updated
24 November 2026). Two designated owners with 30 and 25 percent make a company
owned under OFAC and EU guidance, and not owned under the UK ownership test.
The UK test counts indirect stakes too: shares held by a company count as held by
a person who has a majority stake in it ([Schedule 1, paragraph 9](https://www.legislation.gov.uk/uksi/2019/855/schedule/1/paragraph/9)).
Evidence of control can still bring a company under UK sanctions, as the same FAQ
says.

Practical consequence: a screening result is stated per regime, never as a
single verdict. "Blocked under OFAC" and "not blocked under OFAC" are different
findings from "blocked in the EU" or "blocked in the UK". An exact half, and
any stake reached only by adding different owners together, are where the UK
result can diverge from the US and EU ones.

Databases: [registries/international.md](../registries/international.md#sources-of-record).

## What to record for each attribution

- which identifier holds it
- in which primary source that identifier is confirmed
- which alternative explanations were considered, and what ruled them out
- the probability on the scale in [verification.md](verification.md), and the
  confidence level

Without those four lines an attribution remains a guess, however confident it
sounds.

## The boundary

> [!CAUTION]
> I do not attribute records to private individuals outside a professional
> context with a lawful purpose: compliance, due diligence, journalism,
> security. Publishing established data about a private individual falls under
> none of those. Volunteer identification is not an exception to this: its
> subject is not a private individual ([flow-identification.md](flow-identification.md#b--identification)).
