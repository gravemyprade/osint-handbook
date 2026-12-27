# Registries and databases: Ukraine

[README](../README.md) · [Українська](../uk/registries/ukraine.md)

> [!IMPORTANT]
> Every source above the [Unchecked](#unchecked) section was checked by
> hand with a control query; the date is in the line under its heading. For the
> USR only the access conditions were checked. An entry without a date of checking is
> not treated as confirmed. That rule comes from
> [method/sources.md](../method/sources.md), and it applies to this file too.

**State of this file:** ten sources checked by hand with a control query: five on
07.12 and again on 27.12, five more on 27.12. For the USR only the access
conditions were checked (06.12), the search could not be run without a qualified electronic signature.
The rest are under [Unchecked](#unchecked): the register exists and has a
custodian, but no control query was run, or it did not open. Such an entry is not cited
as a checked source. Aggregators are in a
[separate section](#aggregators).

<details>
<summary><b>Contents</b></summary>

- Checked
  - [USR (access terms only)](#usr--unified-state-register-of-legal-entities-sole-proprietors-and-public-formations)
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
- [Unchecked](#unchecked)
  - [Real property rights (DRRP)](#real-property-rights-register-drrp)
  - [Movable property encumbrances (DRORM)](#movable-property-encumbrances-register-drorm)
  - [Debtors](#unified-register-of-debtors)
  - [Bankruptcy](#register-of-companies-in-bankruptcy-proceedings)
  - [Public formations](#unified-register-of-public-formations)
  - [Fuel licensees and sites](#unified-register-of-fuel-licensees-and-fuel-sites)
  - [VAT, single tax, non-profits](#vat-payers-single-tax-payers-non-profit-organisations)
  - [Land cadastre and cadastral map](#state-land-cadastre-and-public-cadastral-map)
- [Aggregators](#aggregators)
  - [YouControl](#youcontrol)
  - [Opendatabot](#opendatabot)
  - [Clarity Project](#clarity-project)
- [Entry format](#entry-format)

</details>

---

## USR — Unified State Register of Legal Entities, Sole Proprietors and Public Formations

**Access conditions only checked: 2026-12-06** · `usr.minjust.gov.ua/content/free-search` ·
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
  - Every query is bound to the certificate, that is, to me: the register
    knows who looked ([method/flow.md](../method/flow.md), section 2a).
  - An earlier version of this file wrongly said the search was open: the page
    had been read and the search not run. An entry written from a register's
    landing page does not count as checked.
  - Since 19.01.2026 the USR is again published as open data, weekly, without
    contacts, exact location or activity codes
    ([Ministry of Justice on court.gov.ua](https://court.gov.ua/press/news/1954918/)).
  - On 27.12 the site showed an "access restricted" page instead of the form;
    the reason was not established.
- **Not checked:** the search itself and what a result contains (not run
  without a signature); whether the open data sets include founders and
  beneficial owners.

[↑ Top](#registries-and-databases-ukraine)

---

## USRCD — Unified State Register of Court Decisions

**Checked by hand with a control query: 2026-12-07, 2026-12-27** · `reyestr.court.gov.ua` · State Judicial
Administration

- **Why:** court decisions in which a company or person appears; 139,994,802
  documents on 07.12.
- **Access:** free, no account; a "Full access" mode sits behind a login, and
  what it adds was not established.
- **Nuances:**
  - The new version of the register searches words separately: on 27.12
    `Нафтогаз` gave 399,628 and `Нафтогаз України` 398,900. An exact phrase goes
    in quotes: `"Нафтогаз України"` gave 362,578. The search hint also names AND,
    OR, NOT and words within a distance; narrow with filters (court, judge, period, category, case
    number, party status).
  - A registration code is searched in decision texts: `20077720` gave 29,111.
  - On 07.12 `Нафтогаз України` gave 0; which version of the register that was
    is not recorded. The old version is reachable through the "Return to the
    old version" link; it was not checked on 27.12.
  - Selected decisions export to CSV, DOCX and PDF.
  - The register itself warns that it runs in a test (restricted) mode and that access to some decisions may be restricted
    for the safety of judges and participants or over a cyber threat. A missing
    decision does not prove there was no case.
- **Not checked:** AND, OR, NOT and words within a distance; how anonymisation
  looks inside a decision; how the old version behaved on 27.12.

[↑ Top](#registries-and-databases-ukraine)

---

## War and Sanctions — Defence Intelligence of Ukraine

**Checked by hand with a control query: 2026-12-07, 2026-12-27** · `war-sanctions.gur.gov.ua` · Defence Intelligence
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
  - A search by tax number finds the card itself: on 27.12 `7704274402` gave
    one result.
  - A Cloudflare check page may appear before the site.

[↑ Top](#registries-and-databases-ukraine)

---

## State Register of Sanctions — National Security and Defence Council

**Checked by hand with a control query: 2026-12-07, 2026-12-27** · `drs.nsdc.gov.ua` · Office of the NSDC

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

**Checked by hand with a control query: 2026-12-07, 2026-12-27** · `prozorro.gov.ua`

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
- **Not checked:** whether the Complaints filter (on terms, on the buyer's
  decision, on cancellation) carries board decisions.

[↑ Top](#registries-and-databases-ukraine)

---

## E-Data — payments from the treasury account

**Checked by hand with a control query: 2026-12-07, 2026-12-27** · `spending.gov.ua` · Ministry of Finance, state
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
- **Not checked:** a search for a person; a search by registration code on a
  known legal entity.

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
- **Not checked:** the custodian (the site does not name it); a search by
  address and by surname.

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
- **Not checked:** a search by code; how often the PDFs are updated.

[↑ Top](#registries-and-databases-ukraine)

---

## State register of financial institutions — National Bank of Ukraine

**Checked by hand with a control query: 2026-12-27** · `kis.bank.gov.ua` · National Bank of Ukraine

- **Why:** whether a non-bank financial institution is in the register and in
  what state.
- **Access:** without signing in; the National Bank says the system runs in a
  restricted (test) mode.
- **Nuances:**
  - Control on 27.12: `страхова компанія` gave 535 results.
  - A register is chosen first: financial institutions, insurance
    intermediaries, persons that are not financial institutions but provide
    certain financial services.
  - Search by registration code, name, state. Results: type, code, date
    entered, state, address, contacts, head, licences issued by the former
    regulator, Natskomfinposluh (before 01.07.2020).
- **Not checked:** where current National Bank licences are shown; a search by
  registration code; a nil on a nonsense query.

[↑ Top](#registries-and-databases-ukraine)

---

## Unchecked

> [!NOTE]
> The registers below exist and have a custodian, but no control query was
> run in them: on 27.12 some did not open, some require a login, for some only
> a reference page or a file was found. Access conditions come from the custodian's page
> or from news and may differ from what the register actually returns. An entry
> moves up only after a dated check with a control query.

### Ministry of Justice

List of registers — `minjust.gov.ua/m/edini-ta-derjavni-reestri` (named by the
custodian, 2026-12-06); technical administrator — state enterprise National
Information Systems, `nais.gov.ua`.

#### Real property rights register (DRRP)

**Not checked** · `minjust.gov.ua` · Ministry of Justice, operated by National Information Systems

- **Why:** the subject's real estate.
- **Access:** paid and tied to the person who asks.
- **Nuances:** since 27.12.2025 an electronic extract on a legal entity's real
  estate shows only the country and region, without the address or cadastral
  number; banks with an agreement see everything
  ([Cabinet resolution No. 1737 as reported by LIGA](https://biz.ligazakon.net/news/241206_uryad-obmezhiv-dostup-do-danikh-pro-nerukhomst-yuridichnikh-osb-u-derzhrestr)).
  For a legal entity there is now little data.
  The Ministry of Justice site links to `rrp.informjust.ua`, a domain that did
  not resolve on 27.12.
- **Not checked:** price, whether a qualified signature is needed, what is
  shown for an individual.

#### Movable property encumbrances register (DRORM)

**Not checked** · `minjust.gov.ua` · Ministry of Justice

- **Why:** pledges, seizures and other encumbrances on movable property as a
  sign of obligations.
- **Access:** according to the Ministry, anyone can check; search by full name
  and tax number, by name and company code, or by the object (VIN); extract on
  paper or electronic
  ([Ministry of Justice on court.gov.ua](https://court.gov.ua/press/news/2048495)).
- **Not checked:** price, whether a qualified signature is needed, whether the
  search is open without signing in.

#### Unified register of debtors

**Not checked** · `erb.minjust.gov.ua` · Ministry of Justice

- **Why:** whether the subject is a debtor in enforcement proceedings.
- **Access:** anyone can check
  ([Ministry of Justice, 17.06.2026](https://www.kmu.gov.ua/news/miniust-avtomatyzovana-systema-vykonavchoho-provadzhennia-ta-iedynyi-reiestr-borzhnykiv-u-chomu-riznytsia)).
- **Nuances:** the result gives the document date, the enforcement officer,
  the proceedings number and the category of recovery
  ([counterparty check list, dtkt, 2026](https://news.dtkt.ua/law/contractual-relationship/112106-perevirka-kontragenta-u-2026-r-cek-list-dlia-jedr-kabinetu-platnika-podatkiv-ta-insix-derzavnix-rejestriv)).
- **Not checked:** price, search by company code, what a zero means.

#### Register of companies in bankruptcy proceedings

**Not checked** · `asbn.minjust.gov.ua` · Ministry of Justice

- **Why:** whether the subject is in bankruptcy proceedings.
- **Access:** the certificate is free, with a qualified signature, by company code
  ([Ministry of Justice, 09.04.2026](https://www.kmu.gov.ua/news/miniust-roziasniuie-iak-otrymaty-dovidku-pro-perebuvannia-u-protseduri-bankrutstva-onlain)).
- **Nuances:** rulings in bankruptcy cases are also in the
  [USRCD](#usrcd--unified-state-register-of-court-decisions).
- **Not checked:** whether it gives a certificate on any legal entity, not
  only on one's own.

#### Unified register of public formations

**Not checked** · `minjust.gov.ua` · Ministry of Justice

- **Why:** associations, parties, trade unions.
- **Nuances:** the custodian also lists the Register of public associations
  separately; here it is one entry.
- **Not checked:** access and search.

[↑ Top](#registries-and-databases-ukraine)

### State Tax Service

List of registers — `tax.gov.ua/dovidniki--reestri--perelik/reestri` (named by
the custodian, 2026-12-06).

#### Unified register of fuel licensees and fuel sites

**Not checked** · `tax.gov.ua` · State Tax Service

- **Why:** fuel licences and the addresses of fuel sites.
- **Access:** under martial law access to the licensee registers is
  restricted; the exception is data on retail fuel licensees
  ([7eminar, 07.05.2026](https://7eminar.ua/news/19853-podatkivci-poyasnili-poryadok-dostupu-do-rejestriv-licenziativ)).
- **Nuances:**
  - Wholesalers and producers are probably not visible (an assumption drawn
    from that exception).
  - No search, only an xlsx file on the register page (on 27.12 — as of
    25.12.2026, 1.6 MB).
- **Not checked:** fields in the file.

#### VAT payers, single-tax payers, non-profit organisations

**Not checked** · `cabinet.sfs.gov.ua/registers` · State Tax Service

- **Why:** whether the subject is a VAT or single-tax payer; whether an
  organisation is non-profit.
- **Access:** through the Registers menu of the taxpayer e-cabinet
  ([dtkt, 26.02.2024](https://news.dtkt.ua/accounting/automation/89100-iaki-dani-vidkritix-rejestriv-mozna-pereglianuti-v-e-kabineti));
  in May 2023 the Tax Service required signing in with a qualified signature
  ([LIGA, 25.05.2023](https://biz.ligazakon.net/news/219793_dps-povdomila-pro-vdnovlennya-dostupu-do-nizki-publchnikh-elektronnikh-restrv)).
- **Nuances:** on 27.12 "VAT payer register data" redirected to the cabinet
  login page (Diia.Signature, keys).
- **Not checked:** whether single-tax and non-profit data need a login; fields
  shown after login.

[↑ Top](#registries-and-databases-ukraine)

### Other custodians

#### State land cadastre and public cadastral map

**Not checked** · `map.land.gov.ua` · State Geocadastre

- **Why:** a plot, its boundaries and purpose.
- **Nuances:** a draft resolution (March 2026) removes owners, cadastral
  numbers and purpose from the map and open data; whether it was adopted is
  not established
  ([LIGA, 20.03.2026](https://jurliga.ligazakon.net/news/243011_obmezhennya-dostupu-do-restrv-u-vonniy-stan-shcho-zmnitsya-dlya-yuristv-ta-bznesu)).
  If the draft was adopted, almost no data remains there for a company check.
- **Not checked:** what the map shows now.

[↑ Top](#registries-and-databases-ukraine)

---

## Aggregators

> [!NOTE]
> An aggregator retells primary sources: a fact for the report is checked and
> cited in the register itself
> ([method/sources.md](../method/sources.md#why-an-aggregator-is-not-evidence)).
> None of the aggregators here is checked with a control query.

### YouControl

**Not checked** · `youcontrol.com.ua` · private company

- **Why:** a combined company profile from state registers, links between
  companies and people, change monitoring.
- **Access:** without signing in the company card opens, but by the
  service's own words with only "5% of the information"; the rest is in paid
  plans.
- **Nuances:** on 27.12 some fields in the free card were unreadable (a string
  of letters in place of a shareholder, a share of "211.22%", dates like
  "21.21.1112"). Such fields are not cited.
- **Not checked:** which registers and how often it updates.

### Opendatabot

**Not checked** · `opendatabot.ua` · private company

- **Why:** registers, courts, debts and real estate by company code.
- **Access:** without signing in, 5 free card views ("Test access").
- **Not checked:** paid conditions, which registers and how often it updates.

### Clarity Project

**Not checked** · `clarity-project.info` · private project

- **Why:** a company by its code together with its history in Prozorro and
  Prozorro.Sale.
- **Nuances:** on 27.12 a Cloudflare check with a checkbox stood before the site.
- **Not checked:** access conditions, which registers and how often it updates.

[↑ Top](#registries-and-databases-ukraine)

---

## Entry format

Each source is described as:

- date of checking (or "Not checked"), address, custodian
- **Why:** what answer it gives in a check
- **Access:** free, account, qualified signature, payment
- **Nuances:** search pitfalls and limits that change the action or the conclusion
- **Not checked:** what remains unestablished

[↑ Top](#registries-and-databases-ukraine)
