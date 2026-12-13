# Attribution

Attribution is the act of tying a record, an account or an action to a specific
person. It is where the most damage gets done, and the only place where I hold
the strictest threshold.

Separating records that share a name — entity disambiguation — is most of the
work this file describes. What follows is the tests I apply, in the order I
apply them, and the point at which each of them stops being reliable.

**A source may grade its own aliases, and the grading is evidence.** The UN
consolidated list separates a *good quality* alias, sufficient on its own for
a positive identification, from a *low quality* one that is not; OFAC marks
each alias `strong` or weak. Where a source makes that distinction, it is
carried into the report rather than flattened: a match on a weak alias is a
lead, a match on a strong one is closer to an identifier. Where a source makes
no such distinction, every alias is treated as the weak kind.

## The rule

No attribution without a shared identifier.

A name match is not an identifier. A city match is not an identifier. A year of
birth is not an identifier. All of them together are still not an identifier,
however convincing they look.

An identifier is something unique by design: a tax number, a company
registration number, a registry entry number, a case number, a confirmed email
address, a phone number confirmed by two independent sources. An identifier taken only
from breach contents does not attribute, and two different breaches are not
counted as independent sources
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
([registries/ukraine.md](../registries/ukraine.md)) — a route to attribution
when it is there, and no help when it is not. Applied naively, the rule above would make attribution
impossible in the jurisdiction I work in most.

The resolution is that searching by name is **discovery**, not attribution. A
name search produces a candidate set. Every record in it stays marked
unattributed, and the report presents it as a candidate set, with its size.

What converts a candidate into an attribution without a published tax number:

- a registry entry number or company registration number that ties the record to
  a document naming the subject
- a court document that carries identifying particulars the public summary omits
- ownership or corporate filings where the subject is named with a role and a
  date that match an independently established fact

A convergence of non-generic attributes that are independent of each other —
registered address, activity, dates of registration actions — is not on this
list, however improbable it is. It raises the probability of a candidate and is
reported as such, with reasons; the candidate stays unattributed.

Where none of this is available, the output is a candidate set and a stated
limit, not a name. That is an acceptable deliverable. A false attribution is
not.

## In volunteer identification

The rule holds in both tracks. What the volunteer track changes is what may be
done with a candidate before it is attributed.

A match on name, city and year of birth makes a candidate, not an attribution.
The candidate carries a probability from the scale in
[verification.md](verification.md), with its reasons, and a confidence level of
its own. The probability follows how common the name is where it was found:
the same three matches mean less in a large city than in a small one.

That is enough to keep working the line, or to hand the candidate to the
project as a lead. Either way it stays marked unattributed.

A member of the military, an official or a person whose activity directly
supports the aggression is named publicly only after attribution through a
shared identifier.

## Sole proprietors: the multiplicity check

A worked example of a formal match being broken by a structural check.

The registration rule in Ukraine: one natural person holds one active sole
proprietor record, tied to their tax number. Re-registration is possible only
after the previous record is terminated.

Hence the check: if several **active** sole-proprietor records exist under one
full name, those are different people. Not one person with several businesses.
Different people who share a name.

How to use it: having found an aggregator linking a person to a string of
companies on a name match, look up every sole-proprietor record under that name
in the state registry, with its status. Several active ones mean the aggregator
has merged different people, and the whole chain of links built on it collapses.

The check is cheap, takes minutes, and removes entire false constructions.

**Where the check fails.**

It is one-directional. Several active records prove several people. A *single*
active record proves nothing about whose it is: the subject may never have
registered as a sole proprietor at all, and the one record found may belong to a
namesake. The inverse reading — one record, therefore it is him — is the error
this check is supposed to prevent, committed with the check's own authority.

It must be run against the state register, not an aggregator. Aggregators update
with a lag, so two records can both show as active when one was terminated and
the change has not propagated. Run against stale data, the check manufactures
the multiplicity it claims to detect.

And it proves that several people exist, not which record belongs to the person
in question. That still requires an identifier.

## The 50 percent rule in sanctions screening

A special case where attribution carries legal consequences.

Under OFAC's rule, an entity owned 50 percent or more, in the aggregate, by
blocked persons is itself blocked — even if it appears on no list. In the
aggregate means the stakes of several blocked owners are added together.

The practical consequence: checking a company name against a sanctions list is
not sufficient. Ownership has to be unwound and the owners checked.

A stake below 50 percent creates no automatic block, but control can be
exercised by other means — through management, veto rights, or de facto
influence. That is recorded as a risk, not as a fact of blocking.

**The threshold is not the same across regimes, and they must not be merged.**
OFAC's rule is 50 percent or more, in the aggregate. The EU's is now the same:
the Council's best-practices guidance, updated on 3 July 2024 (document
11623/24, paragraph 63), names "the possession of 50% or more of the
proprietary rights of an entity or having majority interest in it", and the
aggregated ownership of the entity should "also be taken into account". In the
EU this is a presumption that can be rebutted case by case (paragraph 66). The guidance is not binding, and before July 2024 it read "more than 50%"
— a screening record older than that may reflect the old test.

The UK differs in two places. Its ownership limb is worded as *more than* 50
percent, which excludes an exact half. And under the UK's Russia regulations
OFSI "would not aggregate different designated persons' shareholdings in a
company, unless, for example," the persons hold them under a joint arrangement
or one controls the other's rights (UK financial sanctions FAQ 4, page updated
24 November 2026). Two designated owners with 30 and 25 percent make a company
owned under OFAC and EU guidance, and not owned under the UK test — on
ownership; evidence of control can still bring it under UK sanctions, as the
same FAQ says.

Practical consequence: a screening result is stated per regime, never as a
single verdict. "Blocked under OFAC" and "not blocked under OFAC" are different
findings from "blocked in the EU" or "blocked in the UK". An exact half, and
any stake reached only by adding different owners together, are where the UK
result can diverge from the US and EU ones.

## What to record for each attribution

- which identifier holds it
- in which primary source that identifier is confirmed
- which alternative explanations were considered, and what ruled them out
- the probability on the scale in [verification.md](verification.md), and the
  confidence level

An attribution without those four lines is a guess wearing a confident face.

## The boundary

I do not attribute records to private individuals outside a professional
context with a lawful purpose — compliance, due diligence, journalism,
security. Publishing established data about a private individual falls under
none of those. Volunteer identification is not an exception to this: its
subject is not a private individual ([flow.md](flow.md#b--identification)).
