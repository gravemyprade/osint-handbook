# Person check

[README](../README.md) · [Українська](../uk/checklists/person.md)

A stricter procedure than the legal entity check, with constraints that do not
apply there. The reasoning behind it is in
[method/flow-commissioned.md](../method/flow-commissioned.md) and
[method/flow.md](../method/flow.md); the route is the commissioned check in the
[README](../README.md#two-routes-through-the-method).

Checklist steps and the method: before starting is the
[opening A](../method/flow-commissioned.md#a--commissioned-check); 1 is
[step 1](../method/flow.md#1--intake-and-verification-of-the-material); 2–5 and
the public office in 5a are [step 3](../method/flow.md#3--records-and-registries);
step 6 and the adverse media in 5a are
[step 2](../method/flow.md#2--discovery-from-the-trace); writing it up is the
[commissioned report](../method/flow-commissioned.md#commissioned-report).

<details>
<summary><b>Contents</b></summary>

- [Before starting: lawful basis and scope](#before-starting-lawful-basis-and-scope)
- [1. Starting data](#1-starting-data)
- [2. How common the name is](#2-how-common-the-name-is)
- [3. Registry roles](#3-registry-roles)
- [4. Sanctions screening](#4-sanctions-screening)
- [5. Litigation presence](#5-litigation-presence)
- [5a. Public office and adverse media](#5a-public-office-and-adverse-media)
- [6. Public digital footprint](#6-public-digital-footprint)
- [Boundaries](#boundaries)
- [Writing it up](#writing-it-up)

</details>

---

## Before starting: lawful basis and scope

- [ ] What the [lawful basis](../method/admissibility.md#three-questions-before-collecting) for this check is
- [ ] Which specific fact has to be established
- [ ] What data is sufficient for that; collect nothing beyond it
- [ ] Which categories are not collected at all in this task

Minimisation is applied to each task separately. Screening a job candidate and
screening a counterparty for sanctions risk have different lawful scopes, and
what belongs in one does not become acceptable in the other.

A task with no stated basis is not taken on.

My own check of the public role of an official or a PEP, from official
sources (declarations, registers), also follows this checklist; their private
life is not covered, and the steps that concern the client and the adverse media
in step 5a are skipped.

## 1. Starting data

- [ ] What is given: name, date of birth, identifier, contact
- [ ] Who supplied it and how reliable that source is
- [ ] Whether a unique identifier is in it

Without an identifier the check stays at the research level and yields no
attribution. This is recorded at the start of the check, so that it does not
come up only at the end.

This does not stop the search. In Ukrainian sources the tax number is generally
not published, so steps 2–5 below are run by name regardless. They produce a
**candidate set**, and the report presents it as one, with its size. What turns
a candidate into an attribution without a published identifier is set out in
[method/attribution.md](../method/attribution.md). Where nothing does, the
deliverable is the candidate set and the stated limit.

## 2. How common the name is

- [ ] How common the surname and given name are
- [ ] How many registry records exist under this name
- [ ] Whether several active sole-proprietor records exist
- [ ] If several, compare them with each other (registration date, place,
      activity codes) to spot a possible double registration of one person

Several active sole-proprietor records under one name almost always mean
different people. The check is cheap and shows which links rest only on a name:
[method/attribution.md](../method/attribution.md).

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 3. Registry roles

- [ ] Sole-proprietor records: status, dates, activity codes; the registered
      address is used only to tell records apart, and the case and the report
      state only whether it matches, not the address itself (see Boundaries)
- [ ] Shareholdings in legal entities
- [ ] Directorships
- [ ] For each record, what confirms it belongs to this person

The last point is the most important one. A record tied only by a name match is
marked unattributed and stays that way until an identifier appears.

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 4. Sanctions screening

- [ ] National and international databases
- [ ] Transliteration variants
- [ ] A [control query](../method/verification.md#the-control-query) in each database
- [ ] Every hit opened and checked against a document or tax number in the
      record; a hit on name and date of birth alone stays a candidate, and the
      report says so
- [ ] The state recorded: currently listed, never listed, expired, cancelled, or
      history not established
- [ ] Date and time of each check

Databases: [registries/ukraine.md](../registries/ukraine.md), [registries/international.md](../registries/international.md#sources-of-record).

## 5. Litigation presence

- [ ] Cases where the person is a party
- [ ] Mentions without participation, recorded separately
- [ ] Primary texts of decisions for significant cases

Criminal convictions are a special category under [Article 7(1) of Law of
Ukraine No. 2297-VI](https://zakon.rada.gov.ua/laws/show/2297-17); pending criminal cases are treated the same way here.
Both are recorded only where they fall directly within the lawful basis of the
check (see [Boundaries](#boundaries)). Otherwise the report states that
criminal proceedings were not examined.

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 5a. Public office and adverse media

- [ ] Whether the person holds or held a public office (declarations register,
      official sites), with the dates
- [ ] Adverse media: the person's name with its transliterations, searched together
      with risk terms as in step 7 of the
      [legal entity checklist](legal-entity.md#7-risk-assessment); a mention tied to
      the person only by a name match is recorded as unattributed

A mention of a conviction or of criminal proceedings is recorded only under the
rule in step 5. Family members and close associates of a PEP are checked only
under a client mandate (see [Boundaries](#boundaries)).

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 6. Public digital footprint

Only within the scope defined at the start.

- [ ] Accounts whose ownership is confirmed, not assumed
- [ ] Confirmation through a shared identifier as defined in
      [method/attribution.md](../method/attribution.md#the-rule): an
      email address or a phone number that two independent sources tie to the
      same person for the same period; a
      link from another resource is a lead, not an identifier
- [ ] What the person publishes about themselves

Correlating accounts by a matching username is a hypothesis. Usernames repeat,
get transferred, and get invented independently.

## Boundaries

> [!CAUTION]
> Not collected and not recorded, regardless of technical availability:
>
> - health data, genetic and biometric data, racial or ethnic origin,
>   political, religious or philosophical beliefs, membership in political
>   parties and trade unions, sex life and sexual orientation, criminal
>   convictions, except in the narrow cases where this falls directly within the
>   lawful basis of the check
> - information about relatives, unless they are the subject of the task; in
>   PEP screening under a client mandate, family members and close associates of the PEP are checked
>   to the extent of their link to the PEP and their register entries
> - home address and current location
> - anything concerning minors

The result is not published. It is passed to the client within the basis, and
shown to anyone else only with the client's consent.

## Writing it up

- [ ] Each record marked as attributed or not
- [ ] For attributed ones, which identifier holds it
- [ ] Every statement [marked as fact, a party's assertion, or assumption](../method/verification.md#three-states-of-a-statement), with its source and date of checking
- [ ] Every nil with its [control query](../method/verification.md#the-control-query)
- [ ] Probability and confidence wherever the conclusion is not direct
- [ ] [Alternative explanations](../method/hypotheses.md) considered
- [ ] [Limitations of the research](../method/verification.md#limitations-of-the-research)
- [ ] A note on [which stages used AI](../method/ai-workflow.md)
