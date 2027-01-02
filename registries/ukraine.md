# Registries and databases: Ukraine

[README](../README.md) · [Українська](../uk/registries/ukraine.md)

> [!IMPORTANT]
> The date after "Checked by hand with a control query" is the day of the last check.
> "Qualified signature required" means that no control query was run in that register:
> without a qualified electronic signature no result is shown online. An entry without
> the "Checked by hand" mark is not treated as confirmed. That is the rule of this directory; the
> requirement to date every check is in
> [method/sources.md](../method/sources.md#date-of-checking).

**State of this file:** of 22 sources, 16 were checked by hand with a control query on
27 and 28.12. Five need a qualified signature: the USR, DRRP, DRORM, the bankruptcy
register and the taxpayer registers. The cadastral map site was unavailable. All six are
under [No control query](#no-control-query); such an entry is not cited as a checked
source. Aggregators are in a [separate section](#aggregators). The check of
28.12 covers the control query only; a fact marked (AI) was seen only by the AI. In
YouControl the check covers only that the `20077720` card opens without signing in.

<details>
<summary><b>Contents</b></summary>

- Checked
  - [USRCD (court decisions)](#usrcd--unified-state-register-of-court-decisions)
  - [War and Sanctions (Defence Intelligence)](#war-and-sanctions--defence-intelligence-of-ukraine)
  - [Sanctions (NSDC)](#state-register-of-sanctions--national-security-and-defence-council)
  - [Prozorro](#prozorro--public-procurement)
  - [E-Data](#e-data--payments-from-the-treasury-account)
  - [Declarations (NACP)](#register-of-declarations--nacp)
  - [Corruption offences (NACP)](#register-of-persons-who-committed-corruption-offences--nacp)
  - [EDESSB (construction)](#edessb--unified-state-electronic-system-in-construction)
  - [Bank ownership (NBU)](#bank-ownership-structure--national-bank-of-ukraine)
  - [Financial institutions (NBU)](#state-register-of-financial-institutions--national-bank-of-ukraine)
  - [Debtors](#unified-register-of-debtors)
  - [Public formations](#unified-register-of-public-formations)
  - [Fuel licensees and sites](#unified-register-of-fuel-licensees-and-fuel-sites)
- [No control query](#no-control-query)
  - [USR](#usr--unified-state-register-of-legal-entities-sole-proprietors-and-public-formations)
  - [Real property rights (DRRP)](#real-property-rights-register-drrp)
  - [Movable property encumbrances (DRORM)](#movable-property-encumbrances-register-drorm)
  - [Bankruptcy](#register-of-companies-in-bankruptcy-proceedings)
  - [VAT, single tax, non-profits](#vat-payers-single-tax-payers-non-profit-organisations)
  - [Land cadastre and cadastral map](#state-land-cadastre-and-public-cadastral-map)
- [Aggregators](#aggregators)
  - [YouControl](#youcontrol)
  - [Opendatabot](#opendatabot)
  - [Clarity Project](#clarity-project)
- [Entry format](#entry-format)

</details>

---

## USRCD — Unified State Register of Court Decisions

**Checked by hand with a control query: 2026-12-27** · `reyestr.court.gov.ua` · State Judicial
Administration

- **Why:** court decisions in which a company or person appears; 139,994,802
  documents on 07.12.
- **Access:** free, no account; a "Full access" mode sits behind a login, and
  what it adds was not established.
- **Nuances:**
  - The new version of the register searches words separately: on 27.12
    `Нафтогаз` gave 399,628 and `Нафтогаз України` 398,900. An exact phrase goes
    in quotes: `"Нафтогаз України"` gave 362,578. The search hint also names AND,
    OR, NOT and words within a distance, not tested; narrow with filters (court, judge, period, category, case
    number, party status).
  - A registration code is searched in decision texts: `20077720` gave 29,111.
  - On 07.12 `Нафтогаз України` gave 0; which version of the register that was
    is not recorded. The old version is reachable through the "Return to the
    old version" link; it was not checked on 27.12.
  - Selected decisions export to CSV, DOCX and PDF.
  - The register itself warns that it runs in a test (restricted) mode and that access to some decisions may be restricted
    for the safety of judges and participants or over a cyber threat. A missing
    decision does not prove there was no case.

[↑ Top](#registries-and-databases-ukraine)

---

## War and Sanctions — Defence Intelligence of Ukraine

**Checked by hand with a control query: 2026-12-27** · `war-sanctions.gur.gov.ua` · Defence Intelligence
(a portal, not a state register)

- **Why:** sanctions on Russian entities and individuals, jurisdiction by
  jurisdiction, with date and a link to the authority's act, plus identifiers
  (taxpayer and registration numbers) for attribution.
- **Access:** all free, with no account or identification.
- **Nuances:**
  - A card carries identifiers: `Ростех` gives taxpayer number 7704274402 and
    registration number 1077799030847, which are confirmed in the linked act
    ([method/attribution.md](../method/attribution.md)). The act is cited, not
    the portal ([checklists/legal-entity.md](../checklists/legal-entity.md)).
  - Only identifiers separate namesakes: `Молния` returns three different
    entities (07.12; not repeated on 27.12); ТОВ «РУСТЕХ ТД» (taxpayer number 7811631539) is not the state
    corporation «Ростех».
  - A two-word query floods the results without the target: `Texas
    Instruments` returns 23 records (07.12; not repeated on 27.12), none of them
    Texas Instruments. Search one
    word.
  - Matching is fuzzy and crosses scripts: `Rostec` returns the Cyrillic card
    first of ten, the rest similar names. Transliteration variants are still
    tried, and each hit is opened and confirmed by identifier.
  - Individuals appear in the same results.
  - Vessels are separate, under "Logistics of war": "Marine vessels", "Shadow fleet",
    "Masters" (from the portal's menu, 30.12, AI; no query was run there). "Marine
    vessels", by [Defence Intelligence's notice of 03.10.2024](https://gur.gov.ua/content/vkradeni-relikvii-tinovyi-flot-usi-fihuranty-sanktsii-novi-rozdily-pro-zlochyny-rosii-na-portali-war-sanctions.html),
    are those used to carry weapons, stolen grain and fuel in breach of sanctions.
  - A search by tax number finds the card itself: on 27.12 `7704274402` gave
    one result.
  - A Cloudflare check page may appear before the site.

[↑ Top](#registries-and-databases-ukraine)

---

## State Register of Sanctions — National Security and Defence Council

**Checked by hand with a control query: 2026-12-27** · `drs.nsdc.gov.ua` · Office of the NSDC

- **Why:** whether a subject is under Ukrainian sanctions now, was before, and
  under which decree; an extract that can be cited.
- **Access:** all free, including the extract (signed or not), with no account
  or identification.
- **Nuances:**
  - A report needs the "Sanction actions" view (37,810 actions): decree number
    and date, annex and position, term, and the replaced decree where the
    record changed. "Sanctioned subjects" only says who is on the list.
  - Three statuses: sanctioned, term expired, revoked. "Not sanctioned now" and
    "never sanctioned" are different answers.
  - A record carries identifiers (for a natural person: date of birth,
    citizenship, identity document number, tax number where known; for an
    entity: country, registration and tax numbers) and the name in several
    scripts. A nil is still checked with
    variants.
  - Subjects include vessels (936 on 27.12) and aircraft (0 on 27.12).
  - A search by tax number also finds other people's records where that number
    is mentioned: `7704274402` gave "Rostec" and an individual.
  - Matching is fuzzy: a surname in Latin returns similar names of other
    people; a hit is confirmed by identifiers.

[↑ Top](#registries-and-databases-ukraine)

---

## Prozorro — public procurement

**Checked by hand with a control query: 2026-12-27** · `prozorro.gov.ua`

- **Why:** procurements where a company was buyer, bidder or supplier:
  contracts, amounts, documents, protocols, with citable identifiers
  (`UA-YYYY-MM-DD-NNNNNN-a`, `-a1` for a contract, `UA-P-` for a plan).
- **Access:** all free; registration is not needed to search.
- **Nuances:**
  - Six separate datasets (procurements, contracts, plans, selections, goods,
    EU procurements): a query in one says nothing about the others.
  - Search a party with the Buyer, Bidder and Procurer filters: they return the
    legal entity with its registration code. The text field also searches item
    names (the Ministry of Defence returns stationery bearing its name). It
    also takes a registration code: on 27.12 `20077720` gave more than 1,000
    results, all on the first page with Naftogaz or its branches as buyer.
  - The counter is capped at "more than 1,000": volume comes from filters or
    open data.
  - Defence procurements are published (buyer, amount, subject, ground under
    [Cabinet Resolution No. 1275](https://www.kmu.gov.ua/npas/pro-zatverdzhennya-osoblivostej-zdijsnennya-oboro-a1275)),
    but the supplier is hidden as "Оборонний постачальник", code 88888888.
    In the text field `88888888` returns nil (27.12).
  - A record openly shows the buyer's contact person with name, phones and
    email.

[↑ Top](#registries-and-databases-ukraine)

---

## E-Data — payments from the treasury account

**Checked by hand with a control query: 2026-12-27** · `spending.gov.ua` · Ministry of Finance, state
institution Open Public Finances

- **Why:** actual payments from the state budget: who paid whom, how much and
  under which contract, with registration codes on both sides. The Prozorro
  identifier field links an announced procurement to the money actually paid.
- **Access:** all free, with export and a public API; Creative Commons
  Attribution licence.
- **Nuances:**
  - The front page has only the party codes and a one-day date window; the
    other filters are on the full search page.
  - A one-day window returns nil for almost anyone. A filter on one payer's
    code returned nothing over eleven months, and it was not established
    whether the code was wrong or the entity absent: a nil under a code says
    nothing until the code is controlled.
  - Some dates in the payment purpose are redacted as `xxxx`.
  - Control on 27.12: recipient 34252469 on 24.12 returned a known transaction
    of UAH 124,091,176.00. The latest date on 27.12 was 24.12.
  - Transaction details show the accounts (IBAN) of both parties.

[↑ Top](#registries-and-databases-ukraine)

---

## Register of declarations — NACP

**Checked by hand with a control query: 2026-12-27** · `public.nazk.gov.ua` · NACP

- **Why:** officials' assets, income and ties, including for PEP checks.
- **Access:** open since 10.12.2023 ([NACP](https://nazk.gov.ua/en/the-nacp-opens-public-access-to-the-register-of-declarations/)); search without signing in.
- **Nuances:**
  - Control on 27.12: the full name of the sitting President returned annual
    declarations, including one of 30.03.2026; a nonsense query returned an
    empty list.
  - Search by full name; filters: type of declaration, year, document type,
    filing period, position category and type, high risk, responsible position.
  - Results hold declarations, corrected declarations and notices of
    significant changes; each document opens in HTML.
  - Until martial law ends part of the declarations are removed from public
    access; by Opendatabot's count up to July 2026, 445,536 declarations of
    99,087 people ([Economichna Pravda](https://epravda.com.ua/biznes/deklaraciji-prihovali-99-tisyach-posadovciv-opendatabot-823916/)).
  - An empty list comes with no message.

[↑ Top](#registries-and-databases-ukraine)

---

## Register of persons who committed corruption offences — NACP

**Checked by hand with a control query: 2026-12-27** · `corruptinfo.nazk.gov.ua` · NACP

- **Why:** whether a person or legal entity was held liable for a corruption
  offence.
- **Access:** search without signing in; an API exists.
- **Nuances:**
  - Control on 27.12: `ТОВАРИСТВО` in the legal-entity tab returned records, a
    nonsense query returned nil.
  - Separate tabs for a person and a legal entity; a legal entity is searched
    by name or registration code. Its record gives the article and the
    offence.
  - On 27.12 the register held 30,894 records.
  - Records are removed: administrative ones after a year, criminal ones once
    the conviction is spent, legal entities after five years
    ([NACP](https://nazk.gov.ua/en/news/register-of-violators-how-it-works-who-is-included-in-it-and-what-changes-the-new-law-introduces)).
    No record does not mean no offence.

[↑ Top](#registries-and-databases-ukraine)

---

## EDESSB — Unified state electronic system in construction

**Checked by hand with a control query: 2026-12-27** · `e-construction.gov.ua`

- **Why:** construction documents for a company or an address.
- **Access:** search without signing in.
- **Nuances:**
  - The search field recognises the query type itself: `20077720` → "company
    registration code", 15 records (technical survey, design documentation,
    technical inventory). By the site's own hints it also searches by address,
    cadastral number and document number; a person only by surname.

[↑ Top](#registries-and-databases-ukraine)

---

## Bank ownership structure — National Bank of Ukraine

**Checked by hand with a control query: 2026-12-27** · `bank.gov.ua/ua/supervision/institutions` · National Bank of Ukraine

- **Why:** a bank's key participants and ultimate owners with their shares,
  from the National Bank itself.
- **Access:** without signing in. A bank is searched by name or code; its card
  has an "Ultimate owners of a qualifying holding" table and a link to the
  ownership structure (a PDF as of a date, for example
  [as of 01.01.2026](https://bank.gov.ua/files/Shareholders/322001/322001_20260101.pdf)).
- **Nuances:**
  - Control on 27.12: `Універсал` gave 15 results, the bank and its branches.
  - The National Bank says the directory is not the State Register of Banks
    and holds no liquidated banks.

[↑ Top](#registries-and-databases-ukraine)

---

## State register of financial institutions — National Bank of Ukraine

**Checked by hand with a control query: 2026-12-28** · `kis.bank.gov.ua` · National Bank of Ukraine

- **Why:** whether a non-bank financial institution is in the register and in
  what state.
- **Access:** without signing in; the National Bank says the system runs in a
  restricted (test) mode.
- **Nuances:**
  - Control on 27.12: `страхова компанія` gave 535 results.
  - One of four lists is chosen first: financial institutions, insurance
    intermediaries, persons that are not financial institutions but provide
    certain financial services, and insurance intermediaries excluded for
    violations.
  - Search by registration code, name, state. Results: type, code, date
    entered, state, address, contacts, head and licences: those issued by the
    former regulator, Natskomfinposluh (before 01.07.2020), and by the National
    Bank (from 01.07.2020), with status, dates and ground.
  - Annulled licences stand in one table with current ones: read the status of
    each row, not the mere presence of a licence.
  - Control on 28.12: code `20474912` gave 1 record, ARX insurance company, with
    National Bank licences and annulled rows.

[↑ Top](#registries-and-databases-ukraine)

---

## Unified register of debtors

**Checked by hand with a control query: 2026-12-28** · [`erb.minjust.gov.ua`](https://erb.minjust.gov.ua/) · Ministry of
Justice

- **Why:** whether the subject is a debtor in enforcement proceedings.
- **Access:** free, without signing in; a legal entity is searched by name or
  company code, a person by full name and date of birth, with the tax number if
  needed. Anyone can check
  ([Ministry of Justice, 17.06.2026](https://www.kmu.gov.ua/news/miniust-avtomatyzovana-systema-vykonavchoho-provadzhennia-ta-iedynyi-reiestr-borzhnykiv-u-chomu-riznytsia)).
- **Nuances:**
  - The result has the debtor's name, who issued the document, the proceedings
    number, the category of recovery and the enforcement officer's contacts (AI).
    There is no sum and no creditor (AI).
  - **A matching code does not yet prove that this company is the debtor.** On 28.12
    `20077720` gave three records, and in one the name is different: Rivneteploenergo
    LLC. By Opendatabot's data, in that one case Naftogaz is the creditor (AI). Read the
    name in every row. If a court issued the document, look for the case in the
    [USRCD](#usrcd--unified-state-register-of-court-decisions) by name; otherwise ask
    the enforcement officer, whose contacts are in the record.
  - A nil means there is no open record, not that there are no debts: the debt may
    not have reached an enforcement officer. After repayment of a debt of up to 10
    minimum wages the record is removed automatically
    ([dtkt, 01.12.2026](https://news.dtkt.ua/state/other/116876-jedinii-rejestr-borznikiv-u-2026-roci-roziasnennia-miniustu-shhodo-posuku-zapisu)).
  - A nonsense query gives "no records found"; one that is too broad asks to narrow
    the terms (AI), and that is not a nil either.
  - Child-support and wage debts are in separate tabs (AI).

[↑ Top](#registries-and-databases-ukraine)

---

## Unified register of public formations

**Checked by hand with a control query: 2026-12-28** · [`rgf.minjust.gov.ua`](https://rgf.minjust.gov.ua/) and the Register
of public associations [`rgo.minjust.gov.ua`](https://rgo.minjust.gov.ua/) · Ministry
of Justice

- **Why:** who runs a party, a public association or a charity.
- **Access:** both free, without signing in or a qualified signature.
- **Nuances:**
  - **These are two different registers, and a nil in one says nothing about the
    other.** `rgf` holds parties, charities, creative unions, chambers of commerce,
    arbitration courts and charters (AI); public associations are not in this list of types,
    they are in `rgo`.
  - A party: on 28.12 `Слуга народу` gave 1 record: status, date, address, phone and
    the governing bodies by name (fields: AI).
  - A public association: `Трансперенсі Інтернешнл` gave 2 different organisations;
    they are told apart by company code. The record has the governing bodies, and
    also the code, address and date of the last change (AI). Search by the code of a
    founding legal entity is also possible (AI).
  - Newer charities are probably not in `rgf` (an assumption): `Повернись живим` gave
    nil, and the latest of 80 `Карітас` records is dated 04.05.2012 (AI). A charity is
    looked up in the
    [USR](#usr--unified-state-register-of-legal-entities-sole-proprietors-and-public-formations).
  - Above 500 matches `rgf` shows nothing and asks to narrow the search (AI).

[↑ Top](#registries-and-databases-ukraine)

---

## Unified register of fuel licensees and fuel sites

**Checked by hand with a control query: 2026-12-28** · `tax.gov.ua` · State Tax Service

- **Why:** fuel licences and the addresses of fuel sites.
- **Access:** under martial law access to the licensee registers is
  restricted; the exception is data on retail fuel licensees
  ([7eminar, 07.05.2026](https://7eminar.ua/news/19853-podatkivci-poyasnili-poryadok-dostupu-do-rejestriv-licenziativ)).
- **Nuances:**
  - Wholesalers and producers are probably not visible (an assumption drawn
    from that exception).
  - No search, only an xlsx file on the register page. As of 28.12.2026 (AI) it has
    19,732 rows: licence number, type, term, name of the company or person, code,
    address of the site, status.
  - **Only some of the licences are in force:** 5,464 (AI), the rest are terminated or
    expired. Read the status column.
  - **Search by code without the leading zeros, not by name.** Ukrnafta's code
    `00135390` gives nil, `135390` gives 1,117 rows. By name in Cyrillic there are
    only 540: some of the others contain Latin letters (AI).
  - In individuals' rows a personal tax number may stand in place of the company
    code (AI): it is personal data, even though the file is open.
  - Whether the file has every licence in force is not established: a nil does not
    prove there is no licence.

[↑ Top](#registries-and-databases-ukraine)

---

## No control query

> [!NOTE]
> The registers below exist and have a custodian, but no control query was run in them:
> five need a qualified signature, and the cadastral map site was unavailable. Access
> conditions come from the custodian's page or from news and may differ from what the
> register actually returns. An entry moves up only after a dated check by hand with a
> control query.

### Ministry of Justice

List of registers — `minjust.gov.ua/m/edini-ta-derjavni-reestri` (named by the
custodian, 2026-12-06); technical administrator — state enterprise National
Information Systems, whose [list](https://nais.gov.ua/registers) has the direct
addresses of the portals.

#### USR — Unified State Register of Legal Entities, Sole Proprietors and Public Formations

**Qualified signature required** · `usr.minjust.gov.ua/content/free-search` ·
Ministry of Justice, operated by the state enterprise National Information
Systems

- **Why:** base data on a legal entity or sole proprietor: founders, ultimate
  beneficial owner, record status, how many sole-proprietor records one person
  holds ([method/attribution.md](../method/attribution.md)).
- **Access:** free, but the search and the full extract need a qualified
  electronic signature, through a web-signature library installed locally.
  Without it there is only the search form. Legal basis:
  [Article 11 of Law No. 755-IV](https://zakon.rada.gov.ua/laws/show/755-15),
  cited on the search page.
- **Nuances:**
  - Every query is bound to the certificate, that is, to the person
    searching: the register knows who looked ([method/flow.md](../method/flow.md#3--records-and-registries)).
  - Since 19.01.2026 the USR is again published as open data, weekly, without
    contacts, exact location or activity codes
    ([Ministry of Justice on court.gov.ua](https://court.gov.ua/press/news/1954918/)).
  - For a public association the governing bodies, and also the code and address
    (AI), are visible without a signature in the
    [Register of public associations](#unified-register-of-public-formations).

#### Real property rights register (DRRP)

**Qualified signature required** ·
[service on Diia](https://diia.gov.ua/services/informaciya-z-derzhavnogo-reyestru-rechovih-prav-na-neruhome-majno)
· Ministry of Justice, operated by National Information Systems

- **Why:** the subject's real estate, mortgages and bans on alienation.
- **Access:** paid and tied to the person who asks: by the service page (28.12), 40
  hryvnias online and 60 offline, the sum may grow with the volume; online a
  qualified signature is needed, and the certificate comes within an hour. Search is
  by person, another person included, or by object. A copy of the page dated 28.12
  said the service was temporarily unavailable; that evening the order button was
  active.
- **Nuances:** since 27.12.2025 an electronic extract on a legal entity's real
  estate shows only the country and region, without the address or cadastral
  number; banks with an agreement see everything
  ([Cabinet resolution No. 1737 as reported by LIGA](https://biz.ligazakon.net/news/241206_uryad-obmezhiv-dostup-do-danikh-pro-nerukhomst-yuridichnikh-osb-u-derzhrestr)).
  By the same report, the restriction lasts for the period of martial law and one
  year after it; the text of the resolution has not been read. For a legal entity
  there is now little data.
  The Ministry of Justice site links to `rrp.informjust.ua`, a domain that did
  not resolve on 27.12. The National Information Systems list has only the status of
  an application and a document check, with no search.

#### Movable property encumbrances register (DRORM)

**Qualified signature required** · [`orm.minjust.gov.ua`](https://orm.minjust.gov.ua/) · Ministry of
Justice

- **Why:** pledges, seizures and other encumbrances on movable property as a
  sign of obligations.
- **Access:** according to the Ministry, anyone can check; search by full name
  and tax number, by name and company code, or by the object (VIN); extract on
  paper or electronic
  ([Ministry of Justice on court.gov.ua](https://court.gov.ua/press/news/2048495)).
  There is no search without a qualified signature: the portal asks for a key at
  once.

#### Register of companies in bankruptcy proceedings

**Qualified signature required** · `asbn.minjust.gov.ua` · Ministry of Justice

- **Why:** whether the subject is in bankruptcy proceedings.
- **Access:** the certificate is free, with a qualified signature, by company code
  ([Ministry of Justice, 09.04.2026](https://www.kmu.gov.ua/news/miniust-roziasniuie-iak-otrymaty-dovidku-pro-perebuvannia-u-protseduri-bankrutstva-onlain)).
- **Nuances:** rulings in bankruptcy cases are also in the
  [USRCD](#usrcd--unified-state-register-of-court-decisions). The site calls the
  certificate "public access", but it leads straight to signing in with a key.
  Whether the register gives a certificate on another company is not established.

[↑ Top](#registries-and-databases-ukraine)

### State Tax Service

List of registers — `tax.gov.ua/dovidniki--reestri--perelik/reestri` (named by
the custodian, 2026-12-06).

#### VAT payers, single-tax payers, non-profit organisations

**Qualified signature required** · [`cabinet.tax.gov.ua/registers`](https://cabinet.tax.gov.ua/registers) ·
State Tax Service

- **Why:** whether the subject is a VAT or single-tax payer; whether an
  organisation is non-profit.
- **Access:** through the Registers menu of the taxpayer e-cabinet
  ([dtkt, 26.02.2024](https://news.dtkt.ua/accounting/automation/89100-iaki-dani-vidkritix-rejestriv-mozna-pereglianuti-v-e-kabineti));
  in May 2023 the Tax Service required signing in with a qualified signature
  ([LIGA, 25.05.2023](https://biz.ligazakon.net/news/219793_dps-povdomila-pro-vdnovlennya-dostupu-do-nizki-publchnikh-elektronnikh-restrv)).
- **Nuances:**
  - Without signing in there are no data: the page says that access to the registers
    is restricted under martial law. The VAT, single-tax and non-profit registers lead
    to the login page (Diia.Signature, keys).
  - The old address `cabinet.sfs.gov.ua` did not open on 28.12.

[↑ Top](#registries-and-databases-ukraine)

### Other custodians

#### State land cadastre and public cadastral map

**Not checked: at the time of the check, 2026-12-30 (AI), the site was unavailable** ·
`map.land.gov.ua` · State Geocadastre

- **Why:** a plot, its boundaries and purpose.
- **Nuances:** a draft resolution (March 2026) removes owners, cadastral
  numbers and purpose from the map and open data; whether it was adopted is
  not established
  ([LIGA, 20.03.2026](https://jurliga.ligazakon.net/news/243011_obmezhennya-dostupu-do-restrv-u-vonniy-stan-shcho-zmnitsya-dlya-yuristv-ta-bznesu)).
  If the draft was adopted, almost no data remains there for a company check.

[↑ Top](#registries-and-databases-ukraine)

---

## Aggregators

> [!NOTE]
> An aggregator retells primary sources: a fact for the report is checked and
> cited in the register itself
> ([method/sources.md](../method/sources.md#why-an-aggregator-is-not-evidence)).
> All three were checked by hand with a control query on 28.12.

### YouControl

**Checked by hand with a control query: 2026-12-28** · `youcontrol.com.ua` · private company

- **Why:** a combined company profile from state registers, links between
  companies and people, change monitoring.
- **Access:** without signing in a "demo dossier" opens, the rest is in paid plans;
  after registration the site promises 10 companies free. The registers and how often
  they update are on the [sources page](https://youcontrol.com.ua/sources/); some sources there
  are marked "archive".
- **Nuances:**
  - What the card shows without signing in varies (AI). On 27.12 the service called it "5%
    of the information", and some fields were unreadable (a string of letters in
    place of a shareholder, a share of "211.22%", dates like "21.21.1112"). On the
    evening of 28.12 `20077720` and `00135390` showed founders, shareholders and
    finances without such distortion. Unreadable fields are not cited.
  - The express analysis and "probable links" are the service's own assessment, not
    a fact.

### Opendatabot

**Checked by hand with a control query: 2026-12-28** · `opendatabot.ua` · private company

- **Why:** registers, courts, debts and real estate by company code.
- **Access:** without signing in, 5 free card views ("Test access"); then from 399
  hryvnias a month for 100 checks, a USR extract costs 99
  ([prices](https://opendatabot.ua/open/prices), 28.12).
- **Nuances:**
  - The card of `20077720` without signing in shows (AI) the address, owners, finances,
    history of changes, tenders and courts. Contacts come after signing in (AI).
  - In enforcement proceedings the service shows the creditor, which the
    [register of debtors](#unified-register-of-debtors) itself does not. But it too
    counts all three records under the code against the company, although in one of
    them the company is the creditor (AI).

### Clarity Project

**Checked by hand with a control query: 2026-12-28** · `clarity-project.info` · private project

- **Why:** a company by its code together with its history in Prozorro and
  Prozorro.Sale.
- **Access:** free, up to 10 views of basic information a day; full data and
  sanctions are paid ([prices](https://clarity-project.info/info/prices/)). On 28.12
  a card opened without signing in.
- **Nuances:**
  - On 28.12 `20077720` without signing in showed (AI) the head, founder, capital,
    subsidiaries and shareholders. The street and contacts are masked with asterisks (AI).
  - **"Tax debt: none" is not evidence.** Beside it the service itself says that some
    State Tax Service registers have not been published since 2022 and the section is
    not updated.
  - On 27.12 a Cloudflare check with a checkbox stood before the site, on 28.12 it
    opened at once.

[↑ Top](#registries-and-databases-ukraine)

---

## Entry format

Each source is described as:

- date of the last check (or "Qualified signature required" or "Not checked"), address,
  custodian
- **Why:** what answer it gives in a check
- **Access:** free, account, qualified signature, payment
- **Nuances:** search pitfalls and limits that change the action or the conclusion

[↑ Top](#registries-and-databases-ukraine)
