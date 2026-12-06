# Registries and databases: international

Sources outside Ukrainian jurisdiction, used when an ownership chain or a
counterparty leads abroad.

Same rule as [ukraine.md](ukraine.md): an entry without a date of checking is
not confirmed.

**State of this file:** 0 of 7 checked. Everything below is on the working list
and has not been verified.

The descriptions under the unchecked entries come from working notes and
general knowledge, not from use. Treating them as established would break the
same rule the file opens with, so they are statements about what each source is
*said* to do, pending the check.

---

## Unchecked

### OpenCorporates
`opencorporates.com` — aggregated company records across many jurisdictions.
An aggregator by construction, so a lead rather than a finding: entries are
compiled from national registries with varying freshness and coverage.
Confirmation goes back to the national registry.
**Not checked.**

### OpenOwnership
`openownership.org` — beneficial ownership data submitted under national
disclosure regimes. Coverage follows which countries publish, so absence of a
record says more about the jurisdiction than about the company.
**Not checked.**

### Historical WHOIS and DNS
`viewdns.info`, `whoxy.com`, `dnshistory.org` — previous domain registrants,
name server changes, infrastructure history. Useful where a company's public
presence changed hands or was rebuilt. Registrant data is largely redacted after
GDPR, so historical records often carry more than current ones.
**Not checked.**

### Email: services registered to an address
`epieos.com` — shows which services an address is registered with and may
surface a profile name or avatar.

What it does **not** do, and an earlier version of this file overstated: it does
not establish that an address belongs to a named person. A profile name is set
by whoever holds the account and can be anything. The output is a stronger or
weaker lead, never the confirmed identifier that
[method/attribution.md](../method/attribution.md) requires. Confirming an
address against a subject takes something the subject controls and published, or
a document that ties the two.
**Not checked.**

### OFAC Sanctions List Search
`sanctionssearch.ofac.treas.gov` — US Treasury sanctions lists. Carries a
minimum name score slider that materially changes the result set: a nil at a
high threshold and a nil at a low one are different findings, and the threshold
used belongs in the report. Name matching is fuzzy, so a working control query
does not rule out a miss on a transliterated name —
[method/verification.md](../method/verification.md).
**Not checked.**

### EU Sanctions Map
`sanctionsmap.eu` — EU sanctions regimes, by regime rather than by person. The
ownership and control wording differs from the OFAC rule, and the difference
matters at exactly 50 percent; the Commission's own guidance governs and has
not been checked against this file —
[method/attribution.md](../method/attribution.md).
**Not checked.**

### Username reuse
`whatsmyname.app`, `usersearch.org`, `idcrawl.com` for current accounts;
`memory.lol` and `spoonbill.io` for historical and changed usernames.
All are aggregators with both false positives and false negatives: a listed hit
is opened and read, an absent platform is checked by hand when there is reason
to expect it. Strength of the lead scales with how unusual the string is.
**Not checked.**

---

## Entry format

As in [ukraine.md](ukraine.md): what it gives without authentication, what it
does not, what requires payment or an account, the custodian, known pitfalls,
and the date of checking.
