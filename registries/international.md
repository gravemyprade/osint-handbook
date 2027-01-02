# Registries and databases: international

[README](../README.md) · [Українська](../uk/registries/international.md)

Sources with global or continental coverage. A national register is not
included: it is opened when a chain of ownership leads to its jurisdiction, and
twelve countries are covered in [countries.md](countries.md). The
exception is the US sanctions and export-control lists and the UK sanctions list:
one state issues them, but their subjects come from all over the world.

> [!IMPORTANT]
> Only an entry with a date of checking in the line under its heading counts as
> checked. An entry without a date is not treated as confirmed. That is the rule of
> this directory; the requirement to date every check is in
> [method/sources.md](../method/sources.md#date-of-checking).

**State of this file:** 26 entries, 19 checked: UN, OFAC, Interpol and ICIJ
(07.12), OpenSanctions and OpenCorporates (09.12), eleven more on 28.12, Wayback
Machine and DPRK Reports on 02.01.2027. The check by hand covers the control
query only; a fact marked (AI) was seen only by the AI. The other sources are under
[Unchecked](#unchecked); the other aggregators are marked "Not checked" in the
[Aggregators](#aggregators) section. Their access conditions were taken from the
custodians' pages (read on 27.12.2026, some from stored copies); such an entry is
not cited as a checked source.

<details>
<summary><b>Contents</b></summary>

- [Sources of record](#sources-of-record)
  - [UN Security Council Consolidated List](#un-security-council-consolidated-list)
  - [OFAC — SDN and Consolidated lists](#ofac--sdn-and-consolidated-lists)
  - [Interpol notices](#interpol-notices)
  - [EU Sanctions List](#eu-consolidated-financial-sanctions-list)
  - [UK Sanctions List](#uk-sanctions-list)
  - [World Bank debarred firms](#world-bank-listing-of-debarred-firms)
  - [Debarment by other development banks](#debarment-by-other-development-banks)
  - [GLEIF — the LEI register](#gleif--the-lei-register)
  - [VIES — VAT numbers in the EU](#vies--vat-numbers-in-the-eu)
  - [TED — Tenders Electronic Daily](#ted--tenders-electronic-daily)
  - [Wayback Machine](#wayback-machine)
- [Unchecked](#unchecked)
  - [BRIS — company registers of EU countries](#bris--company-registers-of-eu-countries)
  - [Insolvency registers of EU countries](#insolvency-registers-of-eu-countries)
  - [EBA — EU register of payment institutions](#eba--eu-register-of-payment-institutions)
  - [IMO GISIS](#imo-gisis)
  - [ICANN Lookup](#icann-lookup)
- [Aggregators](#aggregators)
  - [OpenSanctions](#opensanctions)
  - [OpenCorporates](#opencorporates)
  - [ICIJ Offshore Leaks database](#icij-offshore-leaks-database)
  - [OCCRP Aleph](#occrp-aleph)
  - [Equasis](#equasis)
  - [North Data](#north-data)
  - [WIPO Global Brand Database](#wipo-global-brand-database)
  - [US Consolidated Screening List](#us-consolidated-screening-list)
  - [StAR Asset Recovery Watch](#star-asset-recovery-watch)
  - [DPRK Reports Database](#dprk-reports-database)
- [Entry format](#entry-format)

</details>

---

## Sources of record

These sources hold their own data or serve it straight from the custodian, and each
has a date of checking. The rest are below, under [Unchecked](#unchecked).

### UN Security Council Consolidated List

**Checked by hand with a control query: 2026-12-07** · `scsanctions.un.org/consolidated`, search at
`search.sanctions.un.org` · Security Council committees; the Secretariat keeps
the consolidated version

- **Why:** whether a subject is under UN sanctions, under which regime and with
  which permanent reference number (`QDi.001`, `TAe.001`), which does not change
  with transliteration.
- **Access:** all free, no account or identification; HTML, PDF and
  machine-readable XML.
- **Nuances:**
  - There is no Russia or Belarus regime: the fourteen committees cover
    Al-Qaida and ISIL, the Taliban, Iraq, the DRC, Sudan and South Sudan, the
    DPRK, Iran, Libya, Guinea-Bissau, Yemen, Haiti, Somalia and the CAR. For a
    subject tied to the war against Ukraine an absence here means nothing: the
    check is a formality, never a finding.
  - 733 individuals and 274 entities, updated 20.11.2026, per the page itself.
  - A record separates *good quality a.k.a.* (enough to identify) from *low
    quality a.k.a.* (probably not enough alone); missing data is marked `na`.
  - The search shows its match score: `Taliban` gave 90 records banded high,
    medium and low, each with a number. That number can be quoted in the report.

[↑ Top](#registries-and-databases-international)

### OFAC — SDN and Consolidated lists

**Checked by hand with a control query: 2026-12-07** · `sanctionssearch.ofac.treas.gov` · Office of
Foreign Assets Control, US Treasury

- **Why:** US sanctions in one search: SDN plus the other OFAC lists (Foreign
  Sanctions Evaders, Iran Sanctions Act, Sectoral Sanctions Identifications,
  correspondent-account, Palestinian Legislative Council).
- **Access:** all free, including bulk download, no account or
  identification. The footer gives each list's last update to the second.
- **Nuances:**
  - The result depends on the match-score slider. One query, `Vladimir`: 166
    results at 100, 239 at 85, 359 at 50. A nil depends on the threshold, so the
    report states it. OFAC **gives no recommendation on what threshold is
    appropriate**; the choice is the analyst's.
  - A company owned 50 percent or more by blocked persons is itself blocked and may
    not be on the list; indirect ownership counts
    ([FAQ 401](https://ofac.treasury.gov/faqs/401)). A nil on the name closes nothing
    until the owners are checked.
  - A record carries date and place of birth, nationality, ID and passport
    numbers, gender and addresses; each a.k.a. is graded `strong` or weak
    ([method/attribution.md](../method/attribution.md)). A digital currency
    address is a search field of its own.
  - Program codes name the instrument, not the country (`UKRAINE-EO13660`,
    `BELARUS-EO14038`, `CAATSA-RUSSIA`, `CYBER2`); one person often sits under
    several, and they prohibit different things.
  - The export-control lists of the US Department of Commerce (the Entity List among
    them) are not here; they are searched in the
    [Consolidated Screening List](#us-consolidated-screening-list).

[↑ Top](#registries-and-databases-international)

### Interpol notices

**Checked by hand with a control query: 2026-12-07** ·
`interpol.int/How-we-work/Notices/Red-Notices/View-Red-Notices` · INTERPOL
General Secretariat, on information from member countries

- **Why:** whether a person has a public Red Notice; 6,370 public notices in
  circulation, per the site.
- **Access:** free, no account or identification; filters by name,
  nationality, gender, age, wanted by and keyword.
- **Nuances:**
  - Most notices are restricted to law enforcement; an extract is public only
    at the requesting country's request. An absence is not evidence that a
    person is not wanted, and the report says so in those words.
  - At most 160 results per search, so a broad filter cannot be listed in
    full.
  - The disclaimer allows use only for alerting and seeking information from
    the public, not for commercial purposes. By default, in a paid report a Red
    Notice is only a lead: the fact is confirmed in another source and the
    extract is not copied ([method/admissibility.md](../method/admissibility.md)).

[↑ Top](#registries-and-databases-international)

### EU Consolidated Financial Sanctions List

**Checked by hand with a control query: 2026-12-28** · [`sanctionsmap.eu`](https://www.sanctionsmap.eu/) (the map),
the list file at `data.europa.eu` · European Commission

- **Why:** whether a subject's assets are frozen in the EU, and under which
  regime.
- **Access:** the sanctions map needs no account. The list file (XML, CSV) is
  open on the EU data portal; the Commission's own file page leads to an EU
  Login.
- **Nuances:**
  - The map searches by name and shows the regimes a subject sits under, but
    only the act in the Official Journal of the EU is legally binding: "Search
    results are indicative only". The act goes into the report.
  - Sectoral measures and an asset freeze are different regimes; a hit on the
    map does not yet mean a freeze. On 28.12 `Rosoboronexport` sat under both.
  - The ownership criterion in the Council's guidance has read "50% or more"
    since 3 July 2024
    ([document 11623/24](https://data.consilium.europa.eu/doc/document/ST-11623-2024-INIT/en/pdf),
    paragraph 63). This is the same threshold as OFAC's, but in the EU it is a
    presumption that can be rebutted case by case. Before that it read "more
    than 50%" ([method/attribution.md](../method/attribution.md)).

[↑ Top](#registries-and-databases-international)

### UK Sanctions List

**Checked by hand with a control query: 2026-12-28** · `search-uk-sanctions-list.service.gov.uk` · UK Foreign,
Commonwealth and Development Office (FCDO)

- **Why:** UK sanctions: regime, date of designation, type of prohibition and
  the record's permanent number.
- **Access:** search with no account; the list file in formats from CSV to PDF
  ([custodian's page](https://www.gov.uk/government/publications/the-uk-sanctions-list)).
- **Nuances:**
  - This is the only source of UK designations. The OFSI Consolidated List
    closed on 28.01.2026 and is no longer updated; references to it in older
    reports and guides are out of date.
  - The search reads the whole record: on 27.12 (AI) `Rostec` gave 29 records, and
    only one is the corporation itself (`RUS0238`); the rest mention it.
  - Fuzzy search is off by default: on 27.12 (AI) `Rosoboroneksport` gave nil, and
    `Rosoboronexport` one record, an individual's. On 28.12, with *fuzzy
    search* on, the misspelling gave that same record. A nil is checked with
    spelling variants and with fuzzy search
    ([user guide](https://www.gov.uk/government/publications/the-uk-sanctions-list/uk-sanctions-list-search-tool-user-guide)).
  - A company that a designated person owns or controls may not be on the list,
    yet the prohibition reaches it too. The UK ownership threshold is "more than
    50 percent", which is not the same test as OFAC's "50 percent or more"; under
    the [Russia regulations](https://www.legislation.gov.uk/uksi/2019/855/regulation/7)
    different designated owners' stakes are not added together unless, for
    example, they hold under a joint arrangement
    ([UK financial sanctions FAQ 4](https://www.gov.uk/government/publications/uk-financial-sanctions-faqs/uk-financial-sanctions-faqs)).

[↑ Top](#registries-and-databases-international)

### World Bank listing of debarred firms

**Checked by hand with a control query: 2026-12-28** ·
[`worldbank.org`, Debarred firms](https://www.worldbank.org/en/projects-operations/procurement/debarred-firms)
· World Bank

- **Why:** whether a firm or individual is barred from Bank-financed contracts,
  on what ground and for how long. A hit here is a documented finding of
  misconduct, not an allegation.
- **Access:** free, no account; a searchable table and an Excel file; updated
  every three hours.
- **Nuances:**
  - Cross-debarment carries over some entries of other development banks (ADB,
    EBRD, IDB, AfDB); the Grounds column shows whose decision it is.
  - The second table lists other actions of the Bank that are not debarment.
  - Search by part of the name, without accents or "Ltd", as the site itself
    advises.
  - On 28.12 `China Railway` gave one entry: China Railway 20th Bureau Group,
    until 23.10.2027.
  - A nil means "not now", not "never": whether an entry stays after its term ends is
    not established.

[↑ Top](#registries-and-databases-international)

### Debarment by other development banks

**Checked by hand with a control query: 2026-12-28** ·
[AIIB list](https://www.aiib.org/en/about-aiib/who-we-are/debarment-list/index.html),
which links to the ADB, EBRD, IDB and AfDB lists · the banks themselves

- **Why:** whether another development bank debarred a company, on what ground and
  until when. It complements the World Bank listing.
- **Access:** no account. The AIIB list searches by name and combines its own
  decisions with those of five other banks: 1,452 entries on 27.12 (AI).
- **Nuances:**
  - Mutual recognition is not automatic: among the conditions, the decision is
    public and longer than one year, and a bank may decline
    ([the banks' agreement](https://www.worldbank.org/content/dam/documents/sanctions/other-documents/osd/AgreementforMutualEnforcementofDebarmentDecisions%284.9.2010%29.pdf)).
    A shorter debarment may stand only at the bank that made it.
  - ADB generally does not publish a first debarment ([GIR overview](https://globalinvestigationsreview.com/guide/the-guide-multilateral-development-bank-investigations/second-edition/article/strategic-considerations-sanctions-processes-leading-multilateral-development-banks)).
    A nil in its public list does not mean there was no decision.
  - Each bank has its own term. On 27.12 (AI) China Railway 20th Bureau Group stood at
    AfDB from 24.09.2026 and at the World Bank from 16.10.2026. The report names
    the bank that made the decision.
  - Judging by the dates, entries are removed soon after the term ends: on 28.12 (AI)
    the earliest end date in the AIIB list was 02.12.2026. A nil means "not there
    now". Another bank's decision may not appear in AIIB at once: one AfDB decision,
    of 24.09.2026, was added two weeks later.
  - The control query was run only in the AIIB list, not in the other banks' own lists.

[↑ Top](#registries-and-databases-international)

### GLEIF — the LEI register

**Checked by hand with a control query: 2026-12-28** · [`search.gleif.org`](https://search.gleif.org) · Global Legal
Entity Identifier Foundation

- **Why:** a company's exact name, address and national register number by its
  LEI code; parent and child companies, if they reported them.
- **Access:** all free, no account; CC0 licence; export to CSV, JSON, XML, XLSX.
- **Nuances:**
  - Only an entity that obtained an LEI has one, so a missing record says
    nothing about the company.
  - "Parent" here is the one that consolidates the group's accounts, as reported
    by the company itself. It is not the beneficial owner. On 27.12 (AI) the record of
    Naftogaz of Ukraine showed the exception `NO_KNOWN_PERSON` in place of a
    parent, and the owner, the state, is not visible.
  - `LAPSED` means the record was not renewed on time, so its data may be old.
    On 28.12 `Naftogaz` gave three records, and Naftogaz of Ukraine was
    `LAPSED`.
  - `Registered As` holds the number in the national register: for a Ukrainian
    company the registration code it is then searched by.

[↑ Top](#registries-and-databases-international)

### VIES — VAT numbers in the EU

**Checked by hand with a control query: 2026-12-28** · [`ec.europa.eu/taxation_customs/vies`](https://ec.europa.eu/taxation_customs/vies/)
· European Commission, data from national VAT databases

- **Why:** whether the VAT number an EU counterparty gave in a contract or
  invoice is valid.
- **Access:** free, no account; the number itself is needed, there is no search
  by name.
- **Nuances:**
  - "Invalid" does not always mean invented: the number may not have been
    activated for transactions within the EU, or the registration is not yet
    finalised ([EU guide](https://europa.eu/youreurope/vies_en)). Such a result
    is a reason to ask the counterparty.
  - A country's database is sometimes unavailable; an outage is not recorded as
    "invalid".
  - The name and address are not always shown. On 28.12 (AI) the service returned one
    valid German and one valid Spanish number without a name; a Polish one, in a
    copy of 06.10.2026, had the name and address. Without a name, "valid" does not
    prove that the number belongs to this counterparty.
  - On 28.12 the form confirmed the German number `811569869`, without a name, and
    the Polish `7740001454`.

[↑ Top](#registries-and-databases-international)

### TED — Tenders Electronic Daily

**Checked by hand with a control query: 2026-12-28** · [`ted.europa.eu`](https://ted.europa.eu/en/) · Publications
Office of the EU

- **Why:** whether a company sold to European public bodies: notices, results
  and contract modifications.
- **Access:** search with no account; "All notices" covers the last 10 years.
- **Nuances:** quick search reads the full text of a notice, so a hit does not
  mean a win: on 27.12 (AI) `"Siemens Mobility"` gave 2,198 notices of various types.
  Expert search looks among the winners alone: on 28.12
  `winner-name ~ ("Siemens Mobility")` with the scope All notices gave 737. Whether
  the winner field is filled in older notices is not established.

[↑ Top](#registries-and-databases-international)

### Wayback Machine

**Checked by hand with a control query: 2027-01-02** · [`web.archive.org`](https://web.archive.org/) · Internet Archive

- **Why:** what a company's site showed earlier: addresses, directors and partners
  that later disappeared.
- **Access:** free, no account. On 30.12 `naftogaz.com` had about 4,184 copies, the
  earliest dated 30.05.2002.
- **Nuances:**
  - The date in a copy's address is when the archive captured it, not when the text
    was written. Part of the page may come from another date or from the live site
    ([archive help](https://help.archive.org/help/using-the-wayback-machine/)).
  - A site owner can ask for copies to be excluded, and some pages were never
    captured. A missing copy does not prove the page did not exist.
  - What may be taken from an archive into commissioned work is decided in
    [method/admissibility.md](../method/admissibility.md).

[↑ Top](#registries-and-databases-international)

---

## Unchecked

> [!NOTE]
> The sources below hold their own data or serve it straight from the
> custodian's register, but no control query has been run in them by hand yet.
> Access conditions come from the custodians' pages; the search may not return
> everything described there. The results dated 27.12 and 28.12 and the facts marked (AI)
> here were obtained by the AI in a browser and have not been repeated by hand. An entry moves up only after
> a dated check with a control query.

### BRIS — company registers of EU countries

**Not checked** ·
[e-Justice Portal](https://e-justice.europa.eu/topics/registers-business-insolvency-land/business-registers-search-company-eu_en/)
· European Commission, data from national registers

- **Why:** find a company in another EU country's trade register by name or
  number without knowing what that register is called.
- **Access:** no account; an anti-spam check and acceptance of terms come before
  the search. Paid documents are bought on the national register's site.
- **Nuances:**
  - The portal holds no data of its own: by its description it gathers them from
    national registers at the moment of the query. The report names the national
    register.
  - On 27.12 the form listed 29 countries: the 27 EU members, Liechtenstein and
    Norway. The United Kingdom, Switzerland and Ukraine are not there.

[↑ Top](#registries-and-databases-international)

### Insolvency registers of EU countries

**Not checked** ·
[e-Justice Portal](https://e-justice.europa.eu/topics/registers-business-insolvency-land/bankruptcy-insolvency-registers-search-insolvent-debtors-eu_en)
· European Commission, data from national registers

- **Why:** whether insolvency proceedings were opened against a European company or
  person: type, date and court.
- **Access:** the portal says the information should be free. Before a query the
  characters from a picture have to be typed in and the terms accepted (30.12, AI).
- **Nuances:**
  - Not all countries are connected. On 30.12 (AI) the search form had 21 countries,
    without Czechia, Denmark, Greece, Italy, Portugal and Slovenia. A nil on a
    company from there means nothing. A guide for lawyers (2026) names Slovakia as
    missing too
    ([ELF](https://elf-fae.eu/wp-content/uploads/2026/06/European-e-Justice-Portal-A-guide-for-lawyers.pdf)),
    but the form already has it.
  - The Commission stores no data: the query goes to national registers, and each
    sets its own search criteria and how long a record stays visible. The report
    names the national register.

[↑ Top](#registries-and-databases-international)

### EBA — EU register of payment institutions

**Not checked** ·
[`eba.europa.eu`](https://www.eba.europa.eu/risk-and-data-analysis/data/registers/payment-institutions-register)
· European Banking Authority, data from national regulators

- **Why:** whether a payment company or an electronic money issuer is authorised in
  the EU, by which regulator, and whether it is only an agent.
- **Access:** the search is open.
- **Nuances:**
  - The register "has no legal significance and confers no rights in law": the
    national regulator answers for accuracy. The authorisation is confirmed there.
  - Banks are not here; the EBA keeps a
    [separate register](https://www.eba.europa.eu/risk-and-data-analysis/data/registers)
    for them.
  - Search for the legal entity named in the terms of use, not the service's brand.

[↑ Top](#registries-and-databases-international)

### IMO GISIS

**Not checked** · `gisis.imo.org` · International Maritime Organization (IMO)

- **Why:** identify a vessel by its IMO number when its name or flag has
  changed.
- **Access:** part of the data is public; registration required.
- **Nuances:**
  - The IMO number "remains unchanged during the entire life of the ship",
    including a change of flag, name or owner
    ([IMO](https://www.imo.org/en/OurWork/IIIS/Pages/IMO-Identification-Number-Schemes.aspx)).
    The company and the registered owner have a permanent number of their own.
  - OFAC advises checking through GISIS whether a vessel flies a false or unknown
    flag
    ([guidance on Iranian oil of 16.04.2025](https://ofac.treasury.gov/media/934236/download)).

[↑ Top](#registries-and-databases-international)

### ICANN Lookup

**Not checked** · [`lookup.icann.org`](https://lookup.icann.org/) · ICANN, data from
domain registries and registrars

- **Why:** when a counterparty's domain was registered and through which registrar.
  A young domain at a company with a "long history" is a reason to ask.
- **Access:** free, no account; submitting a query accepts the site's terms.
- **Nuances:**
  - The data come straight from the domain registry or registrar at the moment of
    the query; ICANN does not store them. This is the current state, not a history
    of owners.
  - Personal data are often redacted, so a missing name is not a sign of
    concealment.

[↑ Top](#registries-and-databases-international)

---

## Aggregators

> [!NOTE]
> An aggregator retells primary sources: a fact for the report is checked and
> cited in the register or document itself
> ([method/sources.md](../method/sources.md#why-an-aggregator-is-not-evidence)).
> Eight are checked: OpenSanctions, OpenCorporates, ICIJ, North Data, WIPO, CSL, StAR
> and DPRK Reports. Aleph and Equasis are not.

### OpenSanctions

**Checked by hand with a control query: 2026-12-09** · `opensanctions.org` · OpenSanctions Datenbanken
GmbH, Berlin, per the site's Impressum

- **Why:** one search across many sanctions lists; each listing is a row
  (country, authority, programme, start and end date, reason, link to the
  official publication) that says which list to open.
- **Access:** browser search free with no account; licence CC BY-NC 4.0:
  "Businesses must acquire a data license to use the dataset"; "Compliance
  screening is a commercial use even though it generates no revenue"; free
  keys do not cover "OSINT research done as a business or for clients". My
  conclusion: browser search is not a route the publisher offers for
  commissioned work.
- **Nuances:**
  - The search reads the whole record: `Putin` returned 1,134 results, among
    them people with other surnames. The site recommends its /match API for
    screening.
  - The link goes to the legal instrument (the EU base regulation), not to the
    act that added the name; one EU designation can appear as several rows, and
    national rows have no start date.
  - First seen, last change and last processed are not the date of listing:
    "This marks when the system discovered the change, not when published at
    source" (opensanctions.org/faq/81). Control record: start 2022-02-25,
    first seen 2026-09-15.
  - Name, alias and weak alias are kept apart; Wikidata and similar sources
    are tagged `non-official source`. `Counter-sanctioned` (listed by
    non-democratic countries, often activists and journalists) looks the same
    as `Sanctioned`.

[↑ Top](#registries-and-databases-international)

### OpenCorporates

**Checked by hand with a control query: 2026-12-09** · `opencorporates.com` · OpenCorporates Ltd,
England, per the terms of use

- **Why:** a company in another jurisdiction by number or name: status, type,
  address, other names; 140+ jurisdictions, per the site. By number, a Ukrainian
  company returned exactly one result, and the fields it shows matched the USR
  (Ukraine: 1,824,146 companies, 1,657,956 officers).
- **Access:** free website access is "for personal use only and not for the
  benefit of a corporation or company"; others "must enter into a separate
  contract". Open Database License with attribution ("from OpenCorporates");
  API paid only. Commissioned work needs a contract.
- **Nuances:**
  - Officers and the data source and freshness block need an account, so the
    age of a record is unknown without one; no promise on "accuracy or quality
    of company data".
  - Search sits behind a browser check (HTTP 403 for an automated browser,
    2026-12-09).
  - Coverage is uneven: of 307 registers, 163 have no company count; Russia has
    none. `Ростех` and `Rostec` returned namesakes from other jurisdictions (3
    and 32), not the Russian state corporation. Inactive companies are shown by
    default.

[↑ Top](#registries-and-databases-international)

### ICIJ Offshore Leaks database

**Checked by hand with a control query: 2026-12-07** · `offshoreleaks.icij.org` · International Consortium
of Investigative Journalists

- **Why:** whether a company or person appears among more than 810,000
  offshore companies, foundations and trusts from Offshore Leaks, Bahamas
  Leaks, Panama Papers, Paradise Papers and Pandora Papers.
- **Access:** all free, no account or identification. The database is under the Open
  Database License and its contents under CC BY-SA, with ICIJ always cited
  ([custodian](https://offshoreleaks.icij.org/pages/database)).
- **Nuances:**
  - Results are counted separately for entities, officers, intermediaries and
    addresses; a card shows the incorporating agent, dates, typed links and the
    source investigation. The link column in the results shows a country, not a
    person.
  - A name is not an identifier: a common surname returned 37 entities across
    the British Virgin Islands, Panama and Saint Kitts. The disclaimer itself
    says inclusion does not suggest wrongdoing.
  - **Active** status and an empty "to" date are true as of the leak, not today
    ([method/flow.md](../method/flow.md)).
  - In commissioned work this is an exception to the rule on leaks
    ([method/admissibility.md](../method/admissibility.md#what-stays-out-of-a-commissioned-check)):
    the database is treated as a journalistic publication, a lead. What a register
    confirms is cited from the register; the rest stays unconfirmed: the report
    gives the period of the data and cites ICIJ, not the leaked documents. A client's
    prohibition on leak-derived material overrides that,
    so it is still settled before collecting, per task.

[↑ Top](#registries-and-databases-international)

### OCCRP Aleph

**Not checked** · `aleph.occrp.org` (Aleph Pro) · Organized Crime and Corruption
Reporting Project

- **Why:** documents, leaks and scraped registers in one index; in an
  investigation it shows where to look next.
- **Access:** part of the archive is public; wider access is by application,
  reviewed individually.
- **Nuances:**
  - Not used for a commissioned check: under the
    [Aleph Pro terms](https://aleph.occrp.org/pages/terms) (version of
    12.03.2026) the data are "for the sole purposes of journalism", and
    "know-your-client checks, due diligence checks or insurance-related checks"
    are not permitted unless agreed with OCCRP in writing.
  - Mixed provenance: a hit is traced to its origin before use
    ([method/admissibility.md](../method/admissibility.md)).

[↑ Top](#registries-and-databases-international)

### Equasis

**Not checked** · [`equasis.org`](https://www.equasis.org) · hosted by a French
ministry, data from more than 50 providers

- **Why:** a vessel's owner, manager, class and inspection history in one place.
- **Access:** free, search only after registration.
- **Nuances:**
  - The data come from port state control, classification societies and insurers,
    so the report names the source behind the field.
  - It overlaps GISIS and sometimes disagrees with it; the disagreement is
    recorded with both values, and where the field comes from is checked.

[↑ Top](#registries-and-databases-international)

### North Data

**Checked by hand with a control query: 2026-12-28** · [`northdata.com`](https://www.northdata.com/) · private company

- **Why:** a European company with its history, related people and companies and
  its national register number; 27 countries, per the site.
- **Access:** search and a basic card with no account; the rest in paid Premium.
- **Nuances:**
  - The site's own terms warn that the data are gathered automatically and "may
    be partially or even largely erroneous", and prohibit credit assessments
    based on them ([terms](https://www.northdata.com/_terms)).
  - Matching is fuzzy: on 28.12 `Siemens Mobility GmbH` gave more than 1,000
    results, with a Danish branch and the Munich company on top. The right one is
    identified by its register number.

[↑ Top](#registries-and-databases-international)

### WIPO Global Brand Database

**Checked by hand with a control query: 2026-12-28** · `branddb.wipo.int` · World Intellectual Property Organization

- **Why:** trademarks by owner: an applicant's name and address can link
  companies that share nothing else visible.
- **Access:** free, no account.
- **Nuances:**
  - The database gathers offices' records (90 sources on 27.12, AI), some updated
    years ago; a mark is confirmed at the office that granted it.
  - On 27.12 (AI) the list of sources had no offices of Russia, Belarus, China, Poland
    or Türkiye, while Ukraine was there. A nil on a Russian company does
    not mean it has no trademarks: the database does not show Russian
    registrations.
  - A matching name does not prove a link: on 28.12 the owner `Naftogaz` gave six
    records, and all six belong to an Algerian namesake (AI).
  - In Cyrillic the owner `Нафтогаз` gave nil (AI). The nil alone proves nothing: a known
    owner is run beside it, for example `Metinvest` in Latin letters gave 31 records.
  - The address in the card (AI) is an image, not text: it cannot be copied or found by
    a search on the page.

[↑ Top](#registries-and-databases-international)

### US Consolidated Screening List

**Checked by hand with a control query: 2026-12-28** · [`trade.gov`](https://www.trade.gov/consolidated-screening-list) ·
US Department of Commerce, lists of three departments

- **Why:** whether a company is on the US export-control lists (Entity List, Denied
  Persons, Unverified, Military End-User), which the OFAC search does not have.
- **Access:** free; search, files and API; updated daily.
- **Nuances:**
  - The Entity List is not a sanction: it restricts the supply of goods and does not
    freeze assets. In a report these are different findings.
  - A match is checked against the official list and the Federal Register, as the
    site itself requires.
  - The US Bureau of Industry and Security advises checking counterparties against
    it ([guidance for banks](https://www.bis.gov/media/documents/guidance-financial-institutions-best-practices-compliance-export-administration.pdf)).
  - One query mixes different regimes: on 28.12 `Rostec` gave three records, on the
    SDN, SSI and Entity List (since 03.03.2022, AI). Before concluding, read which list
    the match comes from.
  - A company owned by a listed person or company may not be here, so its owners are
    checked separately.
  - Fuzzy search is off by default (AI). The country filter (AI) drops the Nonproliferation
    Sanctions and ITAR Debarred lists, so a nil with it on is incomplete.

[↑ Top](#registries-and-databases-international)

### StAR Asset Recovery Watch

**Checked by hand with a control query: 2026-12-28** ·
[`star.worldbank.org`](https://star.worldbank.org/asset-recovery-watch-database) ·
World Bank and UNODC

- **Why:** whether an official or a company figures in a case about recovering
  corruption proceeds across borders.
- **Access:** open; filters by country, year, stage and amount.
- **Nuances:**
  - The database is incomplete: only cases with a foreign element, and the custodian
    itself says it is not "a comprehensive accounting"
    ([guide](https://star.worldbank.org/guide-star-asset-recovery-watch-database)).
    A nil proves nothing.
  - A case may rest on an accusation only; the stage is read in the record, and the
    fact in the court decision or official release it refers to.
  - **The form on the database's front page gives a false nil.** On 28.12 `Siemens`
    returned 0 from it with the error (AI) "The submitted value in the Assets Returned US$
    element is not allowed", while the same word in the Keyword Search field on the
    [database page](https://star.worldbank.org/asset-recovery-watch-database/database-search)
    gave 8 records. Search only there.

[↑ Top](#registries-and-databases-international)

### DPRK Reports Database

**Checked by hand with a control query: 2027-01-02** ·
[`dprk-reports.org`, RUSI's description](https://rusi.org/explore-our-research/projects/dprk-reports-database)
· RUSI with NK News

- **Why:** whether a company, person or vessel is mentioned in the reports of the UN
  Panel of Experts on the DPRK. They describe intermediaries that may not be on the
  sanctions lists.
- **Access:** without signing in: search, a graph of relationships, download in JSON
  and CSV (30.12).
- **Nuances:**
  - The reports cover 2010–2023; later mentions are not here. On 30.12 the
    database held 2,306 companies, 2,090 persons and 753 vessels.
  - A mention in a report is not a sanction or a proven violation. The card marks a
    UN sanction separately.
  - The card gives the UN document number and the page, not the paragraph (30.12,
    `Ocean Maritime Management`). The report itself is cited, so the paragraph is
    found there.

[↑ Top](#registries-and-databases-international)

---

## Entry format

Each source is described as:

- date of the last check (or "Not checked"), address, custodian
- **Why:** what answer it gives in a check
- **Access:** free, account, registration, payment
- **Nuances:** search pitfalls and limits that change the action or the conclusion

[↑ Top](#registries-and-databases-international)
