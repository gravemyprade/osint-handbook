# Registries and databases: Ukraine

[README](../README.md) · [Routes](../README.md#two-routes-through-the-method) · [Українська](../uk/registries/ukraine.md)

> [!IMPORTANT]
> Every source above the [Unchecked](#unchecked) section is checked by hand. An entry without a date of checking is
> not treated as confirmed. That rule comes from
> [method/sources.md](../method/sources.md), and it applies to this file too.

**State of this file:** seven sources checked by hand, six of them with a
control query; the company register's search could not be run without a
qualified electronic signature. One source, the medicines regulator, is reachable only intermittently
and stays below, with the observations recorded as observations.

What exists beyond these is indexed in
[ukraine-index.md](ukraine-index.md). Being listed there does not mean being
checked here, and that difference is the reason the two files are kept
separate.

**Contents:** [USR — Unified State Register of Legal Entities, Sole Proprietors and Public Formations](#usr--unified-state-register-of-legal-entities-sole-proprietors-and-public-formations) · [AMCU — Antimonopoly Committee of Ukraine](#amcu--antimonopoly-committee-of-ukraine) · [USRCD — Unified State Register of Court Decisions](#usrcd--unified-state-register-of-court-decisions) · [War and Sanctions — Defence Intelligence of Ukraine](#war-and-sanctions--defence-intelligence-of-ukraine) · [State Register of Sanctions — National Security and Defence Council](#state-register-of-sanctions--national-security-and-defence-council) · [Prozorro — public procurement](#prozorro--public-procurement) · [E-Data — payments from the treasury account](#e-data--payments-from-the-treasury-account) · [Unchecked](#unchecked) · [Entry format](#entry-format)

---

## USR — Unified State Register of Legal Entities, Sole Proprietors and Public Formations

**Checked: 2026-12-06** · `usr.minjust.gov.ua/content/free-search`

**What it gives without authentication.** The search form, and nothing else.
Four record types can be chosen (sole proprietor, legal entity, separate
subdivision, separate subdivision of a foreign-law entity), and the form states
which fields it accepts. Submitting the search opens the qualified electronic
signature screen; no results are returned.

**The free search costs nothing, but it still requires identification.** This
entry exists mainly to record that correction. An earlier version of this file
said the search itself was open. It is not. The error stayed in the file for a
week because the page had only been read and the search had not been run. An
entry written from a register's landing page does not count as checked.

**Legal basis.** [Article 11 of the Law of Ukraine "On State Registration of
Legal Entities, Sole Proprietors and Public Formations"](https://zakon.rada.gov.ua/laws/show/755-15), cited on the search
page itself.

**What requires a qualified electronic signature.** The search, and the full
extract. The signature is made in the browser through a web-signature library
that has to be installed locally; without it the page fails before any
identification happens.

**What this means for the researcher.** Every query is bound to a certificate
that names a real person. Queries here are attributable, and they are
attributed to me. A lookup in this register costs no money, but it leaves a
record of who looked ([method/flow.md](../method/flow.md), section 2a).

**Custodian.** Ministry of Justice of Ukraine. Technical operator: the state
enterprise National Information Systems.

**What I use it for.** Base data on a legal entity, founder structure,
ultimate beneficial owner, record status, and the sole-proprietor multiplicity
check ([method/attribution.md](../method/attribution.md)).

[↑ Top](#registries-and-databases-ukraine)

---

## AMCU — Antimonopoly Committee of Ukraine

**Checked: 2026-12-07** · `amcu.gov.ua`

**What it gives without authentication.** Everything it has. No account, no
payment, no signature, no identification of the reader.

**Three search surfaces, different scopes.** The portal search that opens by
default searches news items, that is, press releases about decisions. The
decisions themselves are not in it. A second surface searches normative documents. The third, under
Законодавство → Рішення АМКУ, is the official document search and the only one
worth using: 8,288 decisions and 101 orders, the most recent dated 19.11.2026.

**What the keyword field actually indexes: titles, not text.** Established with
two control queries. `штраф`, a word that appears in decision titles, returns
833. `товариство`, a word that is in the body of nearly every decision and in
almost no title, returns zero against a collection of 8,288. The field works;
the bodies are not indexed.

**What follows: the main finding of this entry.** Decision titles describe
the subject matter (for example, "Про розстрочення сплати штрафу") and never
name the party. So a counterparty cannot be found here by name. A nil on a
company name is not evidence that no decision concerns that company. This was
confirmed from the other direction: the news search returns
two 2014 items about complaint decisions concerning a named company, while the
decision search returns zero for that same name.

**What it is good for.** Confirming a decision already known by number or date,
and reading its text. Entry to it comes from elsewhere: a procurement complaint
through Prozorro, or an appealed decision through the court register.

**Custodian.** Antimonopoly Committee of Ukraine.

**Still open.** Whether decisions of the complaints collegium in public
procurement belong to this collection at all, or are published only on the
Prozorro side. Not established.

[↑ Top](#registries-and-databases-ukraine)


---

## USRCD — Unified State Register of Court Decisions

**Checked: 2026-12-07** · `reyestr.court.gov.ua`

**What it gives without authentication.** Everything the public mode holds. No
account, no payment, no signature. 139,994,802 documents in the system at the
time of checking. A separate "Повний доступ" mode sits behind a login; what it
adds was not established.

**Its own warning, carried on every page.** The register runs in a test
(limited) mode, and access to the register or to individual decisions may be
restricted to prevent threats to the life and health of judges and
participants, or on signs of a cyber threat. If a document is missing here, it
may have been withheld; its absence does not show that it was never filed.

**The main trap in this register: a two-word query returns a nil.** With
nothing else changed (same field, same button, same session), `Нафтогаз`
returns 397,695 documents and `Нафтогаз України` returns none. The
context field matches a single token, not a phrase. On this control pair, a
search for a name of more than one word comes back empty and looks like an
absence of records; every multi-word search here is treated as suspect.

Consequence for the method: in this register a nil is worthless unless the
query was a single distinctive token. Narrowing is done with the structured
filters, never by adding words.

**Untested.** Whether quotation marks or another operator make a phrase work.

**Filters that do work.** Court region, court name, instance, judge's name,
decision registration number, period of adoption, period of arrival, form of
decision, form of judiciary, case category, case number, status of the parties.

**What a result row carries.** Decision number, form of decision, date of
adoption, date of entry into force, form of judiciary, case number, court,
judge.

**Custodian.** State Judicial Administration of Ukraine.

**Not yet looked at.** How personal data appears inside a decision text, and
what the anonymisation actually removes.

[↑ Top](#registries-and-databases-ukraine)

---

## War and Sanctions — Defence Intelligence of Ukraine

**Checked: 2026-12-07** · `war-sanctions.gur.gov.ua`

Not a state register. A published portal of the Defence Intelligence of
Ukraine, listed here because the work uses it.

**What it gives without authentication.** Everything. No account, no payment,
no signature, no identification of the reader. Sections: components in
weapons, logistics of the war, sanctions lists of partners, legal entities
under sanctions.

**It carries identifiers as well as names.** An entity card gives the full and
short legal name, the Russian taxpayer number, the registration number, the
country and the registered address, with a reasoned basis for inclusion.
Control query: `Ростех` returns the state corporation, taxpayer number
7704274402, registration number 1077799030847. These can be confirmed in the
instrument the card links to, so the check does not rest on matching a name
elsewhere ([method/attribution.md](../method/attribution.md)).

**Sanctions are recorded per jurisdiction, with the document.** The card shows
each jurisdiction separately: a marker with the date of listing and a link to
the instrument where sanctions exist, an empty marker where they do not yet.
The link goes to the issuing authority's own publication. The portal points at
the primary source and does not replace it; the legal entity checklist
requires exactly that ([checklists/legal-entity.md](../checklists/legal-entity.md)).

**It is also a working example of entity disambiguation.** `Молния` returns
three distinct legal entities sharing the name: a research and production
association, a Ufa research and production enterprise, and a Chelyabinsk watch
factory. Separately, ТОВ «РУСТЕХ ТД», taxpayer number 7811631539, is a
different entity from the state corporation «Ростех» despite the near-identical
name. Names collide here in the way the method describes, and the identifiers
separate them.

**Custodian.** Main Directorate of Intelligence, Ministry of Defence of
Ukraine.

**A two-word query over-returns, and the target may not be in the result.**
`Texas Instruments` returns 23 records, none of them Texas Instruments. The
query is split into tokens and matched loosely, so the output fills with
unrelated entities whose names carry one of the words. This is the opposite
failure to the court register, where two words return nothing, and it is the
harder of the two to notice: an empty result is plainly empty, while 23
results look like an answer. A multi-word name is searched here one distinctive token at a
time, and every hit is opened before it is counted.

**The search crosses scripts, and it matches loosely.** `Rostec` in Latin
returns the Cyrillic card of the state corporation as the first of ten
results. The other nine are near-names (ROSTSHIPSERVICE, RICHTEK HONGKONG,
RASTKHAN, «РУСТАКТ», «РУСТЕХДРОН»), so the matching is fuzzy.

Two consequences follow, and they pull in opposite directions. First, on this
one control query the engine crossed scripts by itself, which suggests the
manual transliteration variants add little here. One query does not establish
it, so the variants are still run until more control queries show the same.
Second, a hit means nothing on its own, because a fuzzy result set is mostly
lookalikes. Every hit is opened and checked against its identifier before it
counts.

**It indexes individuals as well as legal entities.** Natural persons appear
in the same result set.

[↑ Top](#registries-and-databases-ukraine)

---

## State Register of Sanctions — National Security and Defence Council

**Checked: 2026-12-07** · `drs.nsdc.gov.ua`

**What it gives without authentication.** Everything, including a generated
extract. No account, no payment, no identification of the reader. An extract
can be produced with or without an electronic signature on it, so the source
yields a citable document rather than a screenshot.

**Two views of the same data, and the second is the one a report needs.**
*Підсанкційні суб'єкти* answers who is listed. *Санкційні дії* answers what was
done, when, and under which instrument: 37,810 actions, each carrying the
presidential decree with its number and date, the annex and the position within
it, the term of application with an end date, and, where the listing was
amended, a link to the earlier decree it replaced. That is the primary
citation, from the register itself.

**Status is three-valued.** The three values (under sanctions, term of
application expired, sanctions cancelled) are counted separately, with filters for current and non-current actions and for
application, amendment and cancellation. A subject absent from the current list
may still be in the register with an expired or cancelled listing. "Not
sanctioned now" and "never sanctioned" are different answers, and this register
separates them in its own records.

**Identifiers are carried in the record.** For a natural person: date of birth,
citizenship, identity document number, tax number where known. For a legal
entity: country of registration, registration number, tax number. Both carry
the subject's name in several spellings and scripts at once, Latin, Cyrillic
and others, as a field of the record. Once a hit is found, the spellings that
manual variants would otherwise supply are in the record; a nil is still tested
with variants.

**Subject types include assets.** Legal entities, natural persons, vessels and
aircraft.

**Matching is fuzzy, as on the Defence Intelligence portal.** A Latin-script
surname returns phonetically similar names belonging to other people. Every hit
is opened and checked against its identifiers.

**Custodian.** Office of the National Security and Defence Council of Ukraine.

[↑ Top](#registries-and-databases-ukraine)

---

## Prozorro — public procurement

**Checked: 2026-12-07** · `prozorro.gov.ua`

**What it gives without authentication.** Everything. Registration exists but
is not needed to search or to read a record.

**Six separate datasets.** Tenders, contracts, plans, selections, goods, and EU
procurement, each a separate tab with its own filters. A query in one says
nothing about the others.

**Counts are capped in the interface.** Every large result set reads "more than
1,000". No exact total is shown, so a statement of volume has to come from the
filters or the open data, never from the result header.

**Free text searches item titles as well as party names.** A query for a buyer
returns procurements whose *product* names contain the words: a search for the
Ministry of Defence returns stationery branded with its name, bought by a
military unit. Party-based search goes through the Замовник, Учасник and
Постачальник filters, not the text box. This is the third distinct behaviour of
a multi-word query across the sources checked here: the court register returns
nothing, the Defence Intelligence portal returns lookalikes, and this one
matches the words in item titles instead of party names.

**What a record carries.** Buyer with registration code, location and category;
contact person with name, telephone numbers and email, published openly;
expected value; classifier code; delivery terms and payment schedule; the
tender documentation and decision protocols as PDFs; the disclosure protocol;
the winning offer; and the contract with its own identifier and value.
Identifiers are citable: `UA-YYYY-MM-DD-NNNNNN-a` for a procurement, the same
with `-a1` for its contract, `UA-P-` for a plan.

**Defence procurement is published, with the supplier removed.** A defence
procurement carries the markers "закупівля без використання електронної
системи" and "оборонна закупівля", names the buyer, the sum, the subject, and
the ground for not competing (in the case examined, a numbered subparagraph of
[Cabinet Resolution No. 1275 of 11 November 2022](https://www.kmu.gov.ua/npas/pro-zatverdzhennya-osoblivostej-zdijsnennya-oboro-a1275) on defence procurement under
martial law), together with the written justification, the protocols and the
contract. What is withheld is the counterparty: the winner appears as
"Оборонний постачальник" under the placeholder code 88888888.

This replaces the note previously carried in these files, that defence
procurement under martial law is unpublished. It is published. The spending is
visible and the recipient is not, which for a counterparty check is a different
and more specific limit.

**The Замовник filter resolves names to legal entities.** It autocompletes
against a list of buyers and returns each with its registration code, so the
selection is an entity rather than a string. Typing the name of the Ministry of
Defence offers the ministry itself, its Defence Procurement Agency and a
sports base belonging to it. These are three separate legal entities whose
names all contain the same words, and their codes separate them. This is the
route for any party-based question. It is also the only route that is not
affected by the text box behaviour described above.

**Still open.** Whether the Скарги filter carries the decisions of the
complaints collegium (the question left open under AMCU), and whether the text
box accepts a registration code as it claims.

[↑ Top](#registries-and-databases-ukraine)

---

## E-Data — payments from the treasury account

**Checked: 2026-12-07** · `spending.gov.ua`

**What it gives without authentication.** Everything, including export of a
result set. A public API is documented, and the content is published under a
Creative Commons Attribution licence.

**Two modes.** Search by transactions, and search by spending units.

**The landing form hides most of the search.** On the front page the only
fields are the registration code of the payer and of the recipient, over a date
range that defaults to a single day. The full search page carries the rest:
code and name separately for each party, payment purpose, amount from and to,
state or local budget, results per page, and **the Prozorro procurement
identifier**. That last field links the two sources: a procurement announced
in one, against the money actually paid in the other.

**What a row carries.** Date of payment, payer with registration code,
recipient with registration code, amount and currency, and the full text of the
payment purpose, which usually names the contract and its date. Identifiers on
both sides of every transaction.

**The purpose text is partly redacted.** Some dates inside it appear as
`xxxx`: "договору РКО від 12.04.xxxx", "за листопад xxxxр." The field is
published, but not in full.

**Control queries, and what they establish.** With no filters and the default
single day, the search returns transactions, so the engine works. A search
filtered to one payer's registration code returned nothing over eleven months.
It was not established whether the cause was a wrong code or an entity that
does not appear in this dataset. The trap here is this: a nil under a code
filter says nothing until the code itself has been controlled,
and the single-day default window will produce a nil for almost any subject
before the code is even reached.

**Custodian.** Ministry of Finance of Ukraine; the portal is run alongside the
E-data platform and the state institution Open Public Finances.

[↑ Top](#registries-and-databases-ukraine)

## Unchecked

Sources from the working list whose availability and access conditions have not
yet been verified. Until they are, they are not part of this reference.

### State Service of Ukraine on Medicines and Drugs Control
`dls.gov.ua` — licensing registers for the manufacture and import of medicines
and for activity involving controlled substances, and the state register of
medicines.

Two observations, and they do not agree.

**Earlier, during casework (date not recorded).** The site opened, but returned
no data from 2022 onwards. The register was reachable; what had stopped was
publication.

**2026-12-07, 00:15.** The site did not load at all, from one network.

The working notes compressed the first of these into "unavailable under martial
law". That is an inference about a cause, and it replaced the observation that
was worth keeping. A register that answers but stops in 2022 is a different
finding from a register that is down, and only the first can be used in a
report. The inference is recorded as an inference, not as the state of the
source.

The fact that the earlier observation cannot be dated is recorded as a finding
in itself. No search log was kept at the time, so the strongest observation
about this source has no date.

The state register of medicines is also published by the Ministry of Health,
separately from this site. **Not checked.**

[↑ Top](#registries-and-databases-ukraine)

---

## Entry format

Each checked source is described as:

- what it gives without authentication
- what it does not give
- what requires authentication or payment, and of what kind
- the legal basis for access, where stated
- the custodian
- known limitations and search pitfalls
- date of checking

[↑ Top](#registries-and-databases-ukraine)
