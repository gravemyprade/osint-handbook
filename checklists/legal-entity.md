# Legal entity check

[README](../README.md) · [Українська](../uk/checklists/legal-entity.md)

A procedure. The reasoning behind it is in
[method/flow-commissioned.md](../method/flow-commissioned.md),
[method/flow.md](../method/flow.md) and
[method/admissibility.md](../method/admissibility.md).

Checklist steps and the method: "Before starting" is
[opening A](../method/flow-commissioned.md#a--commissioned-check); steps 1–6a are
[step 3](../method/flow.md#3--records-and-registries), records and registries;
step 7 rates the risk, next to the [assessment](../method/flow.md#7--assessment);
step 8 is the [commissioned report](../method/flow-commissioned.md#commissioned-report).

The order of steps is not arbitrary: each one rests on data confirmed by the
one before. In particular, sanctions screening is complete only after ownership
has been unwound. Screening the name alone checks only the company and leaves
out the people behind it.

<details>
<summary><b>Contents</b></summary>

- [Before starting](#before-starting)
- [1. Base data](#1-base-data)
- [2. Verification against the primary registry](#2-verification-against-the-primary-registry)
- [3. Ownership structure and ultimate beneficial owner](#3-ownership-structure-and-ultimate-beneficial-owner)
- [4. Sanctions screening](#4-sanctions-screening)
- [5. Litigation history](#5-litigation-history)
- [6. Public spending and procurement](#6-public-spending-and-procurement)
- [6a. Debts, insolvency, debarment](#6a-debts-insolvency-debarment)
- [7. Risk assessment](#7-risk-assessment)
- [8. Writing it up](#8-writing-it-up)

</details>

---

## Before starting

- [ ] The [lawful basis](../method/admissibility.md#three-questions-before-collecting), or a training check of my own in open registries
- [ ] The question to answer, and what data is sufficient for it
- [ ] What stays out of this task

## 1. Base data

- [ ] Full and short legal name
- [ ] Company registration number
- [ ] Date of registration
- [ ] Legal form
- [ ] Registered address
- [ ] Activity codes, principal activity separately
- [ ] Current status: registered, in termination, terminated

Source: the [state registry](../registries/ukraine.md). Data supplied by the company itself is recorded
separately from registry data: it is used for comparison with the registry and
does not count as confirmation. Searching the state register needs a qualified
electronic signature; without one an aggregator gives a lead, and the limitation is
recorded.

## 2. Verification against the primary registry

- [ ] Name and number match what was claimed
- [ ] Status is registered
- [ ] Address matches
- [ ] Director matches
- [ ] Date of the last registration action

A discrepancy is not resolved in favour of the more plausible value. It goes
into the report with [both values and both dates](../method/sources.md#discrepancies).

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 3. Ownership structure and ultimate beneficial owner

- [ ] Founders and their stakes as percentages
- [ ] For corporate founders, unwind the next layer
- [ ] Repeat down every branch until natural persons are reached
- [ ] The UBO as recorded in the registry
- [ ] Reconcile the declared UBO against the one computed from the stakes
- [ ] Control without ownership: veto rights, management, de facto influence

In the EU, a shareholding of 25% plus one share or an ownership interest of
more than 25% is an indication of direct ownership ([Directive (EU) 2015/849, Article
3(6)(a)(i)](https://eur-lex.europa.eu/eli/dir/2015/849/oj/eng)). In Ukraine, the UBO is defined through decisive influence.
Direct ownership of at least 25% of the share capital or voting rights is an
indicator of direct decisive influence, and the same share held through
related persons, trusts or similar arrangements is an indicator of indirect
influence. So is decisive influence through other rights, such as over the
composition of governing bodies or over binding decisions, regardless of
formal ownership. A nominee, agent or mere intermediary holding 25% or more is not
the UBO ([Law of Ukraine No. 361-IX, Article 1(1)(30)](https://zakon.rada.gov.ua/laws/show/361-20)). Both figures, and
control without a shareholding, define who must be disclosed and are not the
point at which the check stops.

Indicators that warrant closer attention: nominee founders with no disclosure
of whom they act for; a registered address shared with dozens of unrelated
entities; circular or multi-layered structures with no commercial rationale; a
founder appearing across many unrelated companies; a change of ownership
shortly before a sanctions decision.

A single indicator does not prove anything on its own; several together are
grounds for enhanced due diligence.

Databases: [registries/ukraine.md](../registries/ukraine.md); aggregators in [registries/ukraine.md](../registries/ukraine.md#aggregators) and [registries/international.md](../registries/international.md#aggregators) (for commissioned work OpenCorporates and OpenSanctions need a contract or licence); company registers of other countries, where a founder or an owner is foreign, in [registries/countries.md](../registries/countries.md).

## 4. Sanctions screening

- [ ] The company under every known name, including former ones
- [ ] The director
- [ ] All founders
- [ ] Ultimate beneficial owners
- [ ] A control query in each database before treating a nil as a nil
- [ ] Transliteration variants for every nil; a hit whose record carries the
      subject's spellings needs none
- [ ] Every hit opened and checked against an identifier, not a name
- [ ] The OFAC 50 percent rule applied at every level of the chain, without
      multiplying the stakes; for the UK, stakes held through a company in which a
      listed person has a majority counted too; control checked separately for the EU
      and the UK
- [ ] The state recorded as one of five: currently listed, never listed,
      listing expired, listing cancelled, or no current listing with the
      history not established

Apply the ownership rule for each regime separately. Under [OFAC](https://www.govinfo.gov/content/pkg/FR-2014-08-14/pdf/2014-19252.pdf), an entity
owned 50 percent or more in the aggregate by blocked persons is itself treated
as blocked, even if absent from every list. EU guidance has used the same
threshold, with aggregation, since July 2024 ([document 11623/24](https://data.consilium.europa.eu/doc/document/ST-11623-2024-INIT/en/pdf), paragraph 63),
as a presumption that can be rebutted case by case (paragraph 66). The UK test
under the [Russia regulations](https://www.legislation.gov.uk/uksi/2019/855/regulation/7) is more than
50 percent and does not add different designated owners together unless, for
example, they hold under a joint arrangement ([OFSI FAQ 4](https://www.gov.uk/government/publications/uk-financial-sanctions-faqs/uk-financial-sanctions-faqs)), so an exact half and an
aggregated stake are where the UK finding can differ. The finding is recorded
per regime and never as one verdict. See
[method/attribution.md](../method/attribution.md).

**Transliteration is not always the analyst's job.** Some sanctions sources
carry the subject's name in several spellings as a field of the record; there,
once a hit is found, generating variants by hand to confirm it adds little. A
nil is still tested with variants: without a record there are no spellings to
rely on. Fuzzy matching on its own does not remove the need for variants: a
search that scores names against a threshold, as OFAC's does, can still
miss a spelling, and there the variants are the test
([method/verification.md](../method/verification.md)). What fuzzy matching does
add is noise: a result set is mostly lookalikes, and the
only thing that separates the subject from them is a registration or tax
number. The check is identifier-first in either case.

**"Not sanctioned" has three possible meanings:** never listed, listed with a
term that has since expired, and listed with the listing later cancelled. A
register of record keeps the three apart. A search of the current list alone
shows only that there is no current listing and cannot tell them apart, and a
counterparty who was listed and is no longer is a different risk from one who
never was. Which of the three was established is written down.

Databases: [registries/ukraine.md](../registries/ukraine.md), [registries/international.md](../registries/international.md#sources-of-record).

## 5. Litigation history

- [ ] Search by registration number
- [ ] Search by name, allowing for spelling variants
- [ ] Separate cases where the company is a party from cases where it is merely
      mentioned
- [ ] For significant cases, the primary text of the decision, not a summary
- [ ] Record the status: pending, decided, in force

Being mentioned in a decision does not make a company a party to the dispute.
That distinction is drawn explicitly.

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 6. Public spending and procurement

- [ ] Participation in public procurement
- [ ] Status as a participant: awards, complaints, disqualifications
- [ ] Decisions of the competition authority (AMCU, `amcu.gov.ua`): the search of decisions indexes only titles, which do not name the party, so a nil on a company's name means nothing; search by decision number or date
- [ ] Budget payments made to the company

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 6a. Debts, insolvency, debarment

- [ ] Debtors register: read the name in every row, not only the code
- [ ] Insolvency: court rulings; the register needs a qualified signature, and
      whether it answers about another company is not established
- [ ] Encumbrances on movable property (needs a qualified signature), where the
      task requires them
- [ ] Corruption offences register: the company, in the legal entities tab; a
      director or an owner only under the rule on convictions in
      [step 5 of the person checklist](person.md#5-litigation-presence)
- [ ] Development-bank debarment lists: the World Bank and the other banks

Databases: [registries/ukraine.md](../registries/ukraine.md), registries/international.md: [World Bank](../registries/international.md#world-bank-listing-of-debarred-firms), [other development banks](../registries/international.md#debarment-by-other-development-banks).

## 7. Risk assessment

- [ ] Jurisdiction
- [ ] Sector
- [ ] Complexity of the ownership structure
- [ ] Politically exposed persons among owners or management
- [ ] Proximity to sanctioned persons
- [ ] Adverse media with a verified primary origin

Adverse media: the company name and the names of its owners and managers, with
their transliterations, are searched, in connection with their role in the
company, together with risk terms (sanctions, court, fraud, corruption) in more
than one search engine
([flow.md](../method/flow.md#2--discovery-from-the-trace)), including archives
and publications from earlier years. Each hit is traced to its first
publication, and its source and date are recorded. A mention is a signal to
check, not a finding: a publication that cites no document is recorded as a
party's assertion
([three states](../method/verification.md#three-states-of-a-statement)); what
a publication cites becomes an established fact only once the document itself
is opened and checked.

The rating is recorded together with its reasoning. "Medium risk" without the
factors behind it can neither be checked nor challenged.

## 8. Writing it up

- [ ] Every statement [marked as fact, a party's assertion, or assumption](../method/verification.md#three-states-of-a-statement)
- [ ] Source and date of checking for each statement
- [ ] Probability and confidence wherever the conclusion is not direct
- [ ] Every nil with its [control query](../method/verification.md#the-control-query)
- [ ] A section on discrepancies between sources
- [ ] The [versions considered](../method/hypotheses.md#how-it-shows-in-the-work) and why each was ruled out
- [ ] A section on the [limitations of the research](../method/verification.md#limitations-of-the-research)
- [ ] A note on [which stages used AI](../method/ai-workflow.md)
