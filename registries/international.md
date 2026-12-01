# Registries and databases: international

Sources outside Ukrainian jurisdiction, used when an ownership chain or a
counterparty leads abroad.

Same rule as [ukraine.md](ukraine.md): an entry without a date of checking is
not confirmed.

**State of this file:** 0 of 5 checked. Everything below is on the working list
and has not been verified. Descriptions are provisional.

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

### Email attribution
`epieos.com` — checks which services an address is registered with, used to
confirm that an address belongs to the subject before anything is built on it.
Confirmation, not discovery: it answers whether an identifier holds, which is
the precondition for attribution ([method/attribution.md](../method/attribution.md)).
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
