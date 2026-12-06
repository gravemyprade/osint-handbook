# Legal entity check

A procedure. The reasoning behind it is in [method/](../method/).

The order of steps is not arbitrary: each one rests on data confirmed by the
one before. In particular, sanctions screening only makes sense after ownership
has been unwound — otherwise what gets screened is a name, not the people
behind it.

---

## 1. Base data

- [ ] Full and short legal name
- [ ] Company registration number
- [ ] Date of registration
- [ ] Legal form
- [ ] Registered address
- [ ] Activity codes, principal activity separately
- [ ] Current status: registered, in termination, terminated

Source: the state registry. Data supplied by the company itself is recorded
separately from registry data: it is there to be checked against, not to serve
as confirmation.

## 2. Verification against the primary registry

- [ ] Name and number match what was claimed
- [ ] Status is active
- [ ] Address matches
- [ ] Director matches
- [ ] Date of the last registration action

Discrepancies are not resolved in favour of the plausible — they go into the
report with both values and both dates.

## 3. Ownership structure and ultimate beneficial owner

- [ ] Founders and their stakes as percentages
- [ ] For corporate founders, unwind the next layer
- [ ] Repeat down every branch until natural persons are reached
- [ ] The UBO as recorded in the registry
- [ ] Reconcile the declared UBO against the one computed from the stakes
- [ ] Control without ownership: veto rights, management, de facto influence

A 25 percent threshold is the common disclosure trigger in EU and Ukrainian
law — **the Ukrainian provision is on the working list and has not been checked
against the statute, so the figure is carried here as working knowledge, not as
a verified norm.** Whatever the figure, it defines who must be disclosed and is
not the point at which the check stops.

Indicators that warrant closer attention: nominee founders with no disclosure
of whom they act for; a registered address shared with dozens of unrelated
entities; circular or multi-layered structures with no commercial rationale; a
founder appearing across many unrelated companies; a change of ownership
shortly before a sanctions decision.

No single indicator proves anything. Several together are grounds for enhanced
due diligence.

## 4. Sanctions screening

- [ ] The company under every known name, including former ones
- [ ] The director
- [ ] All founders
- [ ] Ultimate beneficial owners
- [ ] A control query in each database before treating a nil as a nil
- [ ] Transliteration variants for Latin-script databases

Apply the ownership rule for each regime separately. Under OFAC, an entity owned
50 percent or more in the aggregate by blocked persons is itself treated as
blocked, even if absent from every list. The UK and EU thresholds are worded
differently and an exact half is where they diverge — the finding is recorded
per regime, never as one verdict. See
[method/attribution.md](../method/attribution.md).

Databases: [registries/ukraine.md](../registries/ukraine.md).

## 5. Litigation history

- [ ] Search by registration number
- [ ] Search by name, allowing for spelling variants
- [ ] Separate cases where the company is a party from cases where it is merely
      mentioned
- [ ] For significant cases, the primary text of the decision, not a summary
- [ ] Record the status: pending, decided, in force

Being mentioned in a decision does not make a company a party to the dispute.
That distinction is drawn explicitly.

## 6. Public spending and procurement

- [ ] Participation in public procurement
- [ ] Status as a participant: awards, complaints, disqualifications
- [ ] Decisions of the competition authority
- [ ] Budget payments made to the company

## 7. Risk assessment

- [ ] Jurisdiction
- [ ] Sector
- [ ] Complexity of the ownership structure
- [ ] Politically exposed persons among owners or management
- [ ] Proximity to sanctioned persons
- [ ] Adverse media with a verified primary origin

The rating is recorded together with its reasoning. "Medium risk" without the
factors behind it can neither be checked nor challenged.

## 8. Writing it up

- [ ] Every statement marked as fact, a party's assertion, or assumption
- [ ] Source and date of checking for each statement
- [ ] Probability and confidence wherever the conclusion is not direct
- [ ] A section on discrepancies between sources
- [ ] A section on the limitations of the research
- [ ] A note on which stages used AI
