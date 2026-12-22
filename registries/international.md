# Registries and databases: international

[README](../README.md) · [Routes](../README.md#two-routes-through-the-method) · [Українська](../uk/registries/international.md)

Sources whose coverage is global or continental. A national register, however
useful, is out of scope here: it is opened when a chain of ownership leads to
that jurisdiction.

> [!IMPORTANT]
> The rule from the Ukrainian file applies: an entry without a date of checking
> is not confirmed.

**State of this file:** 6 of 18 entries checked (thirteen sources and five
aggregators in all). A checked entry carries its date and what was seen on the
site. The others are on the working list. Until an entry is checked, its
description comes from working notes and general knowledge and is not based
on use of the source.

Sources and aggregators are kept apart. A source of record holds the fact and
can be cited. An aggregator compiles what others hold, and is a direction to
look ([method/sources.md](../method/sources.md)).

**Contents:**
- [Sources of record](#sources-of-record): [UN Security Council Consolidated List](#un-security-council-consolidated-list) · [EU Consolidated Financial Sanctions List](#eu-consolidated-financial-sanctions-list) · [OFAC — SDN and Consolidated lists](#ofac--sdn-and-consolidated-lists) · [OFSI Consolidated List](#ofsi-consolidated-list) · [Interpol notices](#interpol-notices) · [World Bank listing of debarred firms](#world-bank-listing-of-debarred-firms) · [IMO GISIS](#imo-gisis) · [Equasis](#equasis) · [TED — Tenders Electronic Daily](#ted--tenders-electronic-daily) · [EU Transparency Register](#eu-transparency-register) · [CURIA and HUDOC](#curia-and-hudoc) · [UN Comtrade](#un-comtrade) · [WIPO Global Brand Database](#wipo-global-brand-database)
- [Aggregators](#aggregators): [OpenSanctions](#opensanctions) · [OpenCorporates](#opencorporates) · [OCCRP Aleph](#occrp-aleph) · [ICIJ Offshore Leaks database](#icij-offshore-leaks-database) · [OpenOwnership](#openownership)
- [Record format](#record-format)

---

## Sources of record

### UN Security Council Consolidated List

**Checked: 2026-12-07** · `scsanctions.un.org/consolidated` ·
search at `search.sanctions.un.org`

**What it gives without authentication.** Everything. No account, no payment,
no identification of the reader. The published page redirects to
`main.un.org`; the data itself sits on `scsanctions.un.org` as HTML, XML and
PDF, in two orderings: by name and by permanent reference number. The XML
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
*good quality a.k.a.* (aliases sufficient for a positive identification) from
*low quality a.k.a.*, which are not sufficient. Missing information is not
left blank: it is marked `na`, which means the committee has not obtained it.

**The search is scored, and shows the score.** A control query on `Taliban`
returned 90 records banded high, medium and low, each with its numeric score,
record type, reference number and regime. Because the score is shown, the
analyst can quote the figure they relied on; with a hidden match threshold
that is not possible.

**The most important limit here: there is no Russia or Belarus regime.** The fourteen committees cover Al-Qaida and ISIL,
the Taliban, Iraq, the DRC, Sudan and South Sudan, the DPRK, Iran, Libya,
Guinea-Bissau, Yemen, Haiti, Somalia and the Central African Republic. A
subject connected to the war against Ukraine will not appear on this list for
that conduct, and an absence here says nothing whatever about them. The reason
is structural: a Russia regime would need a Council resolution, which Russia
can veto, and the committees list by consensus. For that work this list is a
formality that is completed, and its result is never a finding.

**Custodian.** The Security Council committees; the Secretariat maintains the
consolidated version.

[↑ Top](#registries-and-databases-international)

### EU Consolidated Financial Sanctions List
The list itself, published by the Commission as a data file, is the source;
the EU Sanctions Map explains regimes and is not the list. The ownership
criterion in the Council's guidance has read "50% or more" since 3 July 2024
([document 11623/24](https://data.consilium.europa.eu/doc/document/ST-11623-2024-INIT/en/pdf), paragraph 63). This is the same threshold as OFAC's, but in
the EU it is a presumption that can be rebutted case by case. Before that it
read "more than 50%" ([method/attribution.md](../method/attribution.md)). **Not checked.**

[↑ Top](#registries-and-databases-international)

### OFAC — SDN and Consolidated lists

**Checked: 2026-12-07** · `sanctionssearch.ofac.treas.gov`

**What it gives without authentication.** Everything, including bulk download
of the SDN list and the Consolidated Non-SDN list. No account, no payment, no
identification of the reader. One search covers the SDN list and the other
lists OFAC administers: Foreign Sanctions Evaders, the Non-SDN Iran Sanctions
Act list, Sectoral Sanctions Identifications, the correspondent-account list,
and the Non-SDN Palestinian Legislative Council list.

**Currency is stated to the second.** The page footer carries the moment each
list was last updated, separately for SDN and Non-SDN. No other source checked
here is that precise about its own freshness.

**The result depends on the slider. One query at three thresholds:**

| Minimum name score | Results |
|---|---|
| 100 | 166 |
| 85 | 239 |
| 50 | 359 |

One query, `Vladimir`, nothing else changed. Dropping the threshold from 100
to 50 more than doubles the result set. A nil in this source depends on
where the slider was left, so a report that does not state the threshold does
not fully describe its search. OFAC says as much itself: the tool uses approximate
string matching, it **gives no recommendation on what threshold is
appropriate**, and it is not a substitute for due diligence. The choice, and
the responsibility for it, are the analyst's.

**Search fields.** Type, name, ID number or digital currency address, program,
address, city, state, country, list. The digital currency address is a
search field of its own here.

**What a record carries.** Date and place of birth, nationality, national
identification number, passport number with its expiry date, gender, and
addresses. These are identifiers of attribution strength, and they are in the
record itself.

**It grades its own aliases.** Each a.k.a. carries a category: `strong` or
weak. This is the second source in this file to separate aliases sufficient
for identification from those that are not; the UN list does the same under
different words ([method/attribution.md](../method/attribution.md)).

**Program codes name the instrument, not the country.** `UKRAINE-EO13660`,
`BELARUS-EO14038`, `CAATSA-RUSSIA`, `CYBER2`. One person often sits under
several at once, and which one matters: the programmes differ in what they
prohibit. The Program Code Key is published alongside the search.

**Custodian.** Office of Foreign Assets Control, US Department of the
Treasury.

[↑ Top](#registries-and-databases-international)

### OFSI Consolidated List
UK Treasury. Issued by one state, global in coverage. The UK ownership
threshold is worded "more than 50 percent", which is not the same test as
OFAC's "50 percent or more", and under the [Russia regulations](https://www.legislation.gov.uk/uksi/2019/855/regulation/7) OFSI does not
add different designated owners' stakes together unless, for example, they hold
under a joint arrangement ([UK financial sanctions FAQ 4](https://www.gov.uk/government/publications/uk-financial-sanctions-faqs/uk-financial-sanctions-faqs)). **Not checked.**

[↑ Top](#registries-and-databases-international)

### Interpol notices

**Checked: 2026-12-07** ·
`interpol.int/How-we-work/Notices/Red-Notices/View-Red-Notices`

**What it gives without authentication.** The public extracts. No account, no
payment, no identification of the reader. Filters: family name, forename,
nationality, gender, current age range, wanted by, and a keyword field. A
result row carries the name, age and nationality; the notice itself adds more.

**Size, stated by the site.** 6,370 public Red Notices in circulation. The
search displays at most 160 per result set, so the results of a broad filter
cannot be listed in full: the site gives the number, but not every record
behind it.

**What is published, and what that means for a nil.** Interpol states that the
majority of Red Notices are restricted to law enforcement, and that extracts
are published at the request of the member country concerned, where public
help may be needed or the person may pose a threat. The public set is
therefore a subset chosen by the requesting state. An absence here is not
evidence that a person is not wanted, and the report says so in those words.

**A usage restriction.** The site's own
disclaimer states that the information may only be used for its designated
purpose (alerting the public and seeking information from the public) and
not for any other purpose or any commercial purpose. Whether a Red Notice
extract can go into a paid counterparty report therefore has to be settled
before collecting ([method/admissibility.md](../method/admissibility.md)).
This file does not settle it in general. By default, in a paid report a Red
Notice is used only as a lead: the fact is confirmed in another source, and
the extract is not copied.

**Other notice types** have their own pages: yellow notices for missing
persons, and the UN Security Council Special Notices, which correspond to
entries on the consolidated list. **Not checked.**

**Custodian.** INTERPOL General Secretariat, on information supplied by the
requesting member countries.

[↑ Top](#registries-and-databases-international)

### World Bank listing of debarred firms
Firms and individuals barred from Bank-financed contracts, with the ground and
the period. Cross-debarment agreements extend some entries to the other
multilateral development banks. A hit is a documented finding of misconduct,
not an allegation. **Not checked.**

[↑ Top](#registries-and-databases-international)

### IMO GISIS
`gisis.imo.org` — IMO numbers, flag history, ownership and management of
vessels. Registration required. A vessel's IMO number does not change with
reflagging or renaming, which is what makes it an identifier.
**Not checked.**

[↑ Top](#registries-and-databases-international)

### Equasis
`equasis.org` — vessel particulars, ownership and management, inspection
history, free with registration. Overlaps GISIS and sometimes disagrees with
it; the disagreement is recorded, and neither source is preferred to settle
it.
**Not checked.**

[↑ Top](#registries-and-databases-international)

### TED — Tenders Electronic Daily
`ted.europa.eu` — EU public procurement notices and awards. Continental
coverage of who sells to European public bodies. **Not checked.**

[↑ Top](#registries-and-databases-international)

### EU Transparency Register
Organisations seeking to influence EU policy, with declared clients and
budgets. Self-declared data in a register of record: what a declaration says is
the party's own assertion, and the fact the register records is that the
declaration is there.
**Not checked.**

[↑ Top](#registries-and-databases-international)

### CURIA and HUDOC
`curia.europa.eu` and `hudoc.echr.coe.int` — case law of the Court of Justice
of the EU and of the European Court of Human Rights. Continental, full text.
**Not checked.**

[↑ Top](#registries-and-databases-international)

### UN Comtrade
`comtrade.un.org` — official trade statistics by country, commodity and
partner. It holds aggregated flows and no individual shipments: it shows what
moved between countries and never shows who shipped it. **Not checked.**

[↑ Top](#registries-and-databases-international)

### WIPO Global Brand Database
`branddb.wipo.int` — trademarks across national and international offices.
Applicant names and addresses link corporate identities that share nothing
else visible. **Not checked.**

[↑ Top](#registries-and-databases-international)

---

## Aggregators

Directions to look. None of these is cited as the origin of a fact; each hit
is followed to the register or document that holds it.

[↑ Top](#registries-and-databases-international)

### OpenSanctions

**Checked: 2026-12-09** · `opensanctions.org`

**What it gives without authentication.** Search and entity pages in the
browser, with no account. The search page states the date the data is
current as of. The licence is the condition that matters: Creative Commons
BY-NC 4.0, and the search page says "free for non-commercial users.
Businesses must acquire a data license to use the dataset." The page on
free use is more direct: "Any use inside a for-profit business requires a
data license", "Compliance screening is a commercial use even though it
generates no revenue", and the free key programme does not cover "OSINT
research done as a business or for clients". The commercial FAQ adds that
the website "is free to use in your browser, but we do not offer it as a
commercial service". The conclusion is mine: a browser search on this site
is not a route the publisher offers for commissioned work. Two other sources
checked in this file carry comparable restrictions: Interpol, above, and
OpenCorporates, below.

**The search reads the whole record, not the name.** The control query
`Putin` returned 1,134 results. Among the first twenty-five are people with
other surnames and an organisation named after the subject: the match can
sit anywhere in a record, including its relationships, so a hit does not
mean that the name matched. The search page says so itself:
"We recommend using the /match API function when implementing a screening
system." This is the redundant-results
mechanism from the Defence Intelligence portal, in a stronger form.

**Where each fact comes from.** An entity card lists every sanctions listing
as a row: country, authority, programme, start and end date. Opening a row
shows the programme identifier, the scope (asset freeze), the reason in the
words of the listing, a record number, and links out to the official
publication. The link is to the legal instrument, not to the act that added
the name: the EU row on the control record points to the base regulation.
The aggregator says which list to open; finding the listing act is still the
analyst's work.

**Several source rows can come from one decision.** The control record shows
twenty-five sources. One EU designation appears as several rows (the
Council, a Commission directorate, and two member states that republish the
EU list), and the national rows carry no start date.

**It grades aliases.** Name, alias and weak alias are kept apart, each with
the number of sources behind it. It is the third source in these files to do so,
after the UN list and OFAC ([method/attribution.md](../method/attribution.md)).

**Non-official sources are labelled.** Wikidata and a research institute's
dataset carry the tag `non-official source` on the card.

**Three dates per record, none of them the date of listing.** First seen,
last change, last processed. The FAQ: "This marks when the system discovered
the change, not when published at source" (opensanctions.org/faq/81). On
the control record the EU row reads start date 2022-02-25 and first seen
2026-09-15; the likeliest reading is that the dataset was re-imported, which
is an assumption. Copying first seen into a report as the date of
designation would be wrong by more than four years.

**A tag that is easy to read the wrong way.** `Counter-sanctioned` marks designation
by "sanctions lists from non-democratic countries which issue their own
sanctions designations, often including pro-democracy activists, journalists,
and human rights proponents". On the control record it sits beside two US
public figures in the associations table, in the same place and style as
`Sanctioned`.

**Custodian.** OpenSanctions Datenbanken GmbH, Berlin, per the site's Impressum. An aggregator: every hit is
followed to the list that holds it.

[↑ Top](#registries-and-databases-international)

### OpenCorporates

**Checked: 2026-12-09** · `opencorporates.com`

**What it gives without authentication.** A company search across what the
home page calls 140+ jurisdictions, and a company card: number, status, type,
jurisdiction, registered address, alternative names. Two things on the card
need an account: the officers ("1 officer available, please log in to see
this data") and the whole "Data source and freshness" block (last update
from source, last change recorded, next update, source). Without an account
there is no way to see how old the record is. Search is behind a browser
verification: on 2026-12-09 a search opened from an automated browser met a
verification page (HTTP 403) instead of results.

**Terms.** The database is under the Open Database License, with attribution:
"Use of any data must be accompanied by a hyperlink reading 'from
OpenCorporates'". Free access through the website is "for personal use only
and not for the benefit of a corporation or company"; anyone else "must enter
into a separate contract". The terms also say: "we cannot make any promises
as to the accuracy or quality of company data." The API is paid only; free
access for journalists, NGOs and universities is by request. For
commissioned work, then, free use of the website is not covered, and a
contract is needed.

**Coverage is uneven, and the site shows it.** Its register table lists 307
registers; 144 carry a company count, 163 are blank. Russia is listed (the
Unified State Register of Legal Entities) with no companies. Ukraine: the
Ministry of Justice register, 1,824,146 companies, 1,657,956 officers, an
openness score of 75.

**Demonstrated on the control queries.** By number, a Ukrainian company returned exactly one result, and the card
matched the Ukrainian state register (USR) on the fields it shows. By name, `Ростех` returned three
companies (in Bulgaria, Belarus and Ukraine, two of them inactive), and `Rostec`
returned 32 across at least fourteen jurisdictions, some matched on a former
name. Neither returned the Russian state corporation, and the jurisdiction
filter had no Russia. A nil would be read as no record. This result looks like an answer, but it
is a list of namesakes from other jurisdictions in place of the one that has
no companies in the site's table. Inactive companies are shown by default.

**Custodian.** OpenCorporates Ltd, registered in England, per the terms of
use. An aggregator: confirmation returns to the national register.

[↑ Top](#registries-and-databases-international)

### OCCRP Aleph
`aleph.occrp.org` — documents, leaks and scraped registers in one index.
Material of mixed provenance: what it surfaces has to be traced to its origin
before use, and some of it cannot lawfully enter a commissioned report
([method/admissibility.md](../method/admissibility.md)). **Not checked.**

[↑ Top](#registries-and-databases-international)

### ICIJ Offshore Leaks database

**Checked: 2026-12-07** · `offshoreleaks.icij.org`

**What it gives without authentication.** Everything. No account, no payment,
no identification of the reader. More than 810,000 offshore companies,
foundations and trusts drawn from the consortium's investigations: Offshore
Leaks, Bahamas Leaks, Panama Papers, Paradise Papers and Pandora Papers, with
the Paradise material split further by the firm or corporate registry it came
from.

**Four categories, counted separately.** Entities, officers, intermediaries
and addresses. A query returns a count for each, so the shape of a hit is
visible before any of it is opened: an address match is not an officer match.

**A result row.** Entity, jurisdiction, what it is linked to, and which
investigation the data came from. The linkage column holds a country and no
person: it shows where the connection runs and does not show who owns what. Unknown values
appear as "Not identified" rather than blank.

**The disclaimer states three of this method's own rules, in the source's
words.** That inclusion is not intended to suggest illegal or improper
conduct; that many people and entities share the same or similar names, and
identities should be confirmed through addresses or other identifiable
information; and that each dataset covers a defined period and some
information has changed since. So a hit here is a lead: its age is known, and
it does not by itself mean wrongdoing.

**Demonstrated on the control query.** A common surname returned 37 entities
across the British Virgin Islands, Panama and Saint Kitts, linked variously
to Taiwan, Hong Kong and Argentina. Almost none of them will be the person a
searcher had in mind. The database is a working example of why a name is not
an identifier ([method/attribution.md](../method/attribution.md)).

**What an entity card carries, and the trap inside it.** Jurisdiction of
registration, linked countries, the agent that incorporated it, the date of
incorporation, and a status. A relationship graph shows typed edges
(*shareholder of*, *intermediary of*), with an officer table giving role, from
and to dates, and the investigation each relationship came from.

The trap is the status. A card reading **Active** sits next to a line saying
the dataset it comes from is current through a year now long past. The status
was true at the time of the leak and may not be true today. An empty "to"
date on a shareholding means the end date was unknown at that moment; it does
not mean the holding continues. Copying
either into a present-tense report states something the source never said.
This is the clearest example in these files of why a finding carries the date
of the state it describes ([method/flow.md](../method/flow.md), the rules
that run throughout). The database accounts for this as well: each card offers a link out
to a live corporate aggregator for the current position.

**An open question, with a default.** The material originates in leaks.
This repository's exclusion list closes breach and leak aggregators for
commissioned work ([method/admissibility.md](../method/admissibility.md)),
while published journalistic investigations are routinely cited in that same
work. By default the database is treated as a journalistic publication: a lead
confirmed in a register of record, with ICIJ cited rather than the leaked
documents. A client's prohibition on leak-derived material overrides that
default, so the question is still settled before collecting, per task.

**Custodian.** International Consortium of Investigative Journalists.

[↑ Top](#registries-and-databases-international)

### OpenOwnership
`openownership.org` — beneficial ownership data compiled from national
disclosure regimes. The Open Ownership Register, which searched it in one
place, closed on 29 November 2024; Open Ownership says the existing data stays
available as bulk datasets, but the notice does not say whether that data is
still updated. Coverage follows which countries publish, so an
absence says more about the jurisdiction than about the company. A declaration
found here is confirmed in the national register that holds it. **Not
checked.**

[↑ Top](#registries-and-databases-international)

---

## Record format

As in the Ukrainian file: what it gives without authentication, what it does
not, what requires payment or an account, the custodian, known traps, whether
the source identifies the researcher, and the date of checking.

[↑ Top](#registries-and-databases-international)
