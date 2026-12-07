# Registries and databases: international

Sources whose coverage is global or continental. A national register, however
useful, is out of scope here: it is opened when a chain of ownership leads to
that jurisdiction, and it does not belong in a reference of international
sources.

The rule from the Ukrainian file applies: an entry without a date of checking
is not confirmed.

**State of this file:** 1 of 21 checked — fourteen sources and seven aggregators. Everything below is on the working
list. The descriptions come from working notes and general knowledge, not from
use — they are statements of what each source is said to do, until checked.

Sources and aggregators are kept apart. A source of record holds the fact and
can be cited. An aggregator compiles what others hold, and is a direction to
look ([method/sources.md](../method/sources.md)).

---

## Sources of record

### UN Security Council Consolidated List

**Checked: 2026-12-07** · `scsanctions.un.org/consolidated` ·
search at `search.sanctions.un.org`

**What it gives without authentication.** Everything. No account, no payment,
no identification of the reader. The published page redirects to
`main.un.org`; the data itself sits on `scsanctions.un.org` as HTML, XML and
PDF, in two orderings — by name and by permanent reference number. The XML
endpoints are the machine-readable version, so bulk work needs no scraping.

**Size and currency.** 733 individuals and 274 entities, last updated
20 November 2026, stated on the page itself.

**The permanent reference number is an identifier, and it carries the
regime.** `QDi.001` is an individual under the Al-Qaida regime, `TAe.001` an
entity under the Taliban regime, and so on across fourteen committees. The
number does not change when a name is transliterated differently.

**The record grades its own aliases.** Besides four separate name fields, the
original script, date and place of birth, nationality, passport and national
identification numbers, address and date of listing, each entry separates
*good quality a.k.a.* — aliases sufficient for a positive identification —
from *low quality a.k.a.*, which are not. Missing information is marked `na`,
meaning the committee has not obtained it, rather than left blank.

**The search is scored, and shows the score.** A control query on `Taliban`
returned 90 records banded high, medium and low, each with its numeric score,
record type, reference number and regime. Unlike a hidden match threshold, the
figure the analyst relied on can be quoted.

**The limit that matters most here, and it is not a small one: there is no
Russia or Belarus regime.** The fourteen committees cover Al-Qaida and ISIL,
the Taliban, Iraq, the DRC, Sudan and South Sudan, the DPRK, Iran, Libya,
Guinea-Bissau, Yemen, Haiti, Somalia and the Central African Republic. A
subject connected to the war against Ukraine will not appear on this list, and
an absence here says nothing whatever about them. The reason is structural —
listings require the Security Council — and it will not change. For that work
this list is a formality to be completed, never a finding.

**Custodian.** The Security Council committees; the Secretariat maintains the
consolidated version.

### EU Consolidated Financial Sanctions List
The list itself, published by the Commission as a data file, is the source;
the EU Sanctions Map explains regimes and is not the list. The ownership and
control wording differs from OFAC and the difference matters at exactly 50
percent; the Commission's own guidance governs, and it has not been read
against this file. **Not checked.**

### OFAC — SDN and Consolidated lists
`sanctionssearch.ofac.treas.gov` — US Treasury. Issued by one state, global in
coverage. The minimum name-match slider changes the result set, and the
threshold used belongs in the report. Name matching is fuzzy, so a working
control query does not rule out missing a transliterated name. **Not checked.**

### OFSI Consolidated List
UK Treasury. Issued by one state, global in coverage. The UK ownership
threshold is worded "more than 50 percent", which is not the same test as
OFAC's "50 percent or more". **Not checked.**

### Interpol notices
`interpol.int/How-we-work/Notices` — published notices only; the full database
is not public. An absence here means nothing about whether a person is wanted.
**Not checked.**

### World Bank listing of debarred firms
Firms and individuals barred from Bank-financed contracts, with the ground and
the period. Cross-debarment agreements extend some entries to the other
multilateral development banks. A hit is a documented finding of misconduct,
not an allegation. **Not checked.**

### IMO GISIS
`gisis.imo.org` — IMO numbers, flag history, ownership and management of
vessels. Registration required. A vessel's IMO number does not change with
reflagging or renaming, which is what makes it an identifier.
**Not checked.**

### Equasis
`equasis.org` — vessel particulars, ownership and management, inspection
history, free with registration. Overlaps GISIS and sometimes disagrees with
it; the disagreement is recorded, not resolved by preference.
**Not checked.**

### TED — Tenders Electronic Daily
`ted.europa.eu` — EU public procurement notices and awards. Continental
coverage of who sells to European public bodies. **Not checked.**

### EU Transparency Register
Organisations seeking to influence EU policy, with declared clients and
budgets. Self-declared data in a register of record: the declaration is a
party's assertion, its presence in the register is the fact.
**Not checked.**

### CURIA and HUDOC
`curia.europa.eu` and `hudoc.echr.coe.int` — case law of the Court of Justice
of the EU and of the European Court of Human Rights. Continental, full text.
**Not checked.**

### UN Comtrade
`comtrade.un.org` — official trade statistics by country, commodity and
partner. Aggregated flows, not shipments: it answers what moved between
countries, never who shipped it. **Not checked.**

### WIPO Global Brand Database
`branddb.wipo.int` — trademarks across national and international offices.
Applicant names and addresses link corporate identities that share nothing
else visible. **Not checked.**

### OpenOwnership
`openownership.org` — beneficial ownership declared under national disclosure
regimes. Coverage follows which countries publish, so an absence says more
about the jurisdiction than about the company. Listed as a source rather than
an aggregator because it publishes the declarations themselves.
**Not checked.**

---

## Aggregators

Directions to look. None of these is cited as the origin of a fact; each hit
is followed to the register or document that holds it.

### OpenSanctions
`opensanctions.org` — consolidated sanctions and politically exposed person
data from many official lists, with the originating list shown per entity.
Its value is telling you which official list to open. **Not checked.**

### OpenCorporates
`opencorporates.com` — company records compiled across jurisdictions, with
differing freshness and completeness. Confirmation returns to the national
register. **Not checked.**

### OCCRP Aleph
`aleph.occrp.org` — documents, leaks and scraped registers in one index.
Material of mixed provenance: what it surfaces has to be traced to its origin
before use, and some of it cannot lawfully enter a commissioned report
([method/admissibility.md](../method/admissibility.md)). **Not checked.**

### ICIJ Offshore Leaks database
`offshoreleaks.icij.org` — entities and officers from the offshore leak
investigations. Historic by nature: an entry describes a structure at the time
of the leak. **Not checked.**

### Historical WHOIS and DNS
`viewdns.info`, `whoxy.com`, `dnshistory.org` — previous registrants, name
server changes, infrastructure history. Registrant data is largely redacted
after GDPR, so historical records often carry more than current ones.
**Not checked.**

### Email to registered services
`epieos.com` — which services an address is registered with, sometimes with a
profile name or avatar. It does not establish that the address belongs to a
named person: a profile name is set by whoever holds the account.
**Not checked.**

### Username reuse
`whatsmyname.app`, `usersearch.org`, `idcrawl.com` for current accounts;
`memory.lol` and `spoonbill.io` for historical and changed handles. False
positives in both directions; the strength of the lead depends on how unusual
the string is. **Not checked.**

---

## Record format

As in the Ukrainian file: what it gives without authentication, what it does
not, what requires payment or an account, the custodian, known traps, whether
the source identifies the researcher, and the date of checking.
