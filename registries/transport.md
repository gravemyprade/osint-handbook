# Registries and databases: vessels and aircraft

[README](../README.md) · [Українська](../uk/registries/transport.md)

A register says who is recorded as the owner of a vessel or an aircraft; a
tracker says where its signal was. These are different facts: movement does not
prove ownership, and a register entry does not say where the vessel is now.

> [!IMPORTANT]
> Transport tracking is for identification only. In a commissioned check only a
> vessel's AIS history may be used, and only in a sanctions check; a specific
> person's transport is not tracked there
> ([method/admissibility.md](../method/admissibility.md#two-tracks-kept-apart),
> [method/flow.md](../method/flow.md#2--discovery-from-the-trace)). This file
> describes sources and does not change those limits.

**State of this file:** 13 entries, none checked by hand with a control query.
Access conditions were taken from the custodians' pages on 27.12.2026, and where
the custodian does not state them, from guides, which is said in the entry. The
results dated 27.12 were obtained by the AI in its own browser and have not been
repeated by hand. Such an entry is not cited as a checked source
([method/sources.md](../method/sources.md)).

<details>
<summary><b>Contents</b></summary>

- [What a signal says and what it does not](#what-a-signal-says-and-what-it-does-not)
- [Registers: vessels](#registers-vessels): [ITU MARS](#itu-mars--call-signs-and-mmsi) · [Paris MoU](#paris-mou--ship-inspections) · [Tokyo MOU](#tokyo-mou--ship-inspections) · [State Ship Register of Ukraine](#state-ship-register-of-ukraine)
- [Registers: aircraft](#registers-aircraft): [FAA registry](#faa-registry--united-states) · [G-INFO](#g-info--united-kingdom) · [Civil aircraft register of Ukraine](#civil-aircraft-register-of-ukraine)
- [Vessel trackers](#vessel-trackers): [MarineTraffic](#marinetraffic) · [VesselFinder](#vesselfinder) · [Global Fishing Watch](#global-fishing-watch)
- [Aircraft trackers](#aircraft-trackers): [ADS-B Exchange](#ads-b-exchange) · [Flightradar24](#flightradar24) · [OpenSky Network](#opensky-network)
- [Entry format](#entry-format)

</details>

---

## What a signal says and what it does not

These limits are common to all the trackers below.

**Vessels (AIS)**

- A missing signal does not prove it was switched off. The vessel may be out of
  range of receivers; not every vessel carries AIS; the master may switch it off
  if its operation endangers the ship
  ([IMO resolution A.1106(29)](https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/AIS/Resolution%20A.1106%2829%29.pdf),
  paragraphs 2, 3 and 22). At the same time OFAC names a long absence of AIS in
  high-risk areas as something to look into
  ([guidance of 16.04.2025](https://ofac.treasury.gov/media/934236/download)).
- A signal can be spoofed
  ([MarineTraffic](https://support.marinetraffic.com/en/articles/12116057-why-do-vessel-positions-and-tracking-data-show-inaccuracies-or-irregularities)).
  The crew enters the destination and draught by hand, so they are the vessel's
  statement, not a fact.
- The first three digits of an MMSI stand for the flag state, so the number is
  reassigned when the flag changes
  ([ITU-R M.585-10](https://www.itu.int/dms_pubrec/itu-r/rec/m/R-REC-M.585-10-202604-I!!PDF-E.pdf)).
  Search by the IMO number.
- The IMO number has been used for identity fraud too: C4ADS described cases
  where a number was obtained for a vessel that does not exist
  ([Unmasked, 2021](https://c4ads.org/wp-content/uploads/2021/09/Unmasked-Brief.pdf)).

**Aircraft (ADS-B, MLAT)**

- Some aircraft are hidden by the services at the owner's request. An empty
  result in one service does not mean the aircraft did not fly.
- The LADD programme removes an aircraft from the data supplied by the FAA but
  does not change the signal itself. Under the PIA programme an aircraft in US
  airspace transmits a temporary address that is not in the registry
  ([FAA](https://www.faa.gov/air_traffic/technology/equipadsb/privacy)).
- Because of GPS jamming and spoofing an aircraft may transmit a false position.
  MLAT computes it from the time the signal reaches several receivers: it does
  not need the aircraft's GPS, but it is less precise
  ([Flightradar24](https://www.flightradar24.com/blog/aviation-explainer-series/how-flightradar24-uses-mlat-to-counter-gps-jamming/)).
- The registration mark and ICAO address can change with the owner or the state
  of registry; the manufacturer's serial number does not
  ([OCCRP](https://www.occrp.org/en/project/russian-asset-tracker/faq-what-is-plane-tracking)).

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Registers: vessels

A vessel's owner, manager and IMO number are in the international file:
[IMO GISIS](international.md#imo-gisis) and [Equasis](international.md#equasis).
Vessels under sanctions and the "shadow fleet" are in the
[NSDC sanctions register](ukraine.md#state-register-of-sanctions--national-security-and-defence-council)
and on the
[War and Sanctions](ukraine.md#war-and-sanctions--defence-intelligence-of-ukraine)
portal.

### ITU MARS — call signs and MMSI

**Not checked** · [`itu.int`, MARS](https://www.itu.int/en/ITU-R/terrestrial/mars) ·
International Telecommunication Union (ITU), from states' notifications

- **Why:** compare the name, call sign, MMSI and flag in an AIS signal with what
  the state notified to the ITU.
- **Access:** free, no account; updated daily. Search by name, MMSI, call sign or
  vessel number.
- **Nuances:**
  - On 27.12 the IMO number `9811000` gave 1 record: EVER GIVEN, call sign A8AB9,
    MMSI 636026627, Liberia.
  - A missing record means only that the state has not notified the vessel, not
    that it does not exist.
- **Not checked:** what the full card shows; whether old MMSIs remain after a
  change of flag.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Paris MoU — ship inspections

**Not checked** · [`parismou.org`, Inspection search](https://parismou.org/inspection-search/) ·
Paris Memorandum of Understanding on Port State Control; the THETIS database is
run by EMSA

- **Why:** a vessel's inspections, deficiencies and detentions in ports of Europe
  and the North Atlantic. The date and port of an inspection show where the
  vessel was, independently of AIS (a conclusion from the purpose of the
  database; the fields have not been checked).
- **Access:** the search page is open; it says nothing about an account.
- **Nuances:**
  - The custodian allows the data to be stored in other systems and passed on only
    with written consent.
  - On 27.12 an automatic browser check stood before the page, and the search was
    not run.
- **Not checked:** the search itself, the fields and the depth of history.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Tokyo MOU — ship inspections

**Not checked** · [`tokyo-mou.org`, PSC Database](https://www.tokyo-mou.org/inspections-detentions/psc-database/) ·
Tokyo Memorandum of Understanding; the APCIS database was developed and is hosted
by a centre in Russia

- **Why:** the same for ports of Asia and the Pacific.
- **Access:** the search is public.
- **Nuances:**
  - **The database is hosted in Russia, so the query most likely goes there.** In
    the custodian's words, it "is developed and hosted by the Information and
    Coordinating Center on Port and Flag State Control of the Russian Federation".
    The rule for such services applies: no account and no payment
    ([method/sources.md](../method/sources.md#why-an-aggregator-is-not-evidence)).
    [Equasis](international.md#equasis) also shows the inspection history.
  - Commissioned work needs permission: the data "should not be used for any
    commercial purposes… without prior permission by the Tokyo MOU".
  - A record shows the vessel's condition at the time of inspection.
- **Not checked:** the search was not run; the depth of history.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### State Ship Register of Ukraine

**Not checked** · [`data.gov.ua`, dataset](https://data.gov.ua/dataset/d3aee671-a29b-494e-877f-29f78a3e4581) ·
State Service of Maritime, Inland Waterway Transport and Shipping of Ukraine

- **Why:** whether a vessel is recorded under the Ukrainian flag.
- **Access:** free, no account; xlsx files, CC BY licence.
- **Nuances:**
  - There is no search, only files. Updates are quarterly: on 27.12 the latest
    file was as of 01.10.2026.
  - The page holds ten files, the first for August 2024. Comparing them should
    show when a vessel entered the register or left it (an assumption, the files
    were not opened).
- **Not checked:** the fields in the file, including whether the owner and IMO
  number are there; the Ship Book (Суднова книга) is a separate dataset and was not opened.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Registers: aircraft

The first characters of a registration mark point to the state of registry: `N`
is the United States, `G` the United Kingdom, `UR` Ukraine. The search is run in
that state's register. Three registers are given here, not a full list. The
recorded owner is rarely the beneficial owner
([OCCRP](https://www.occrp.org/en/project/russian-asset-tracker/faq-what-is-plane-tracking)).

### FAA registry — United States

**Not checked** · [`registry.faa.gov`](https://registry.faa.gov/AircraftInquiry/Search/NNumberInquiry) ·
US Federal Aviation Administration (FAA)

- **Why:** the recorded owner of an aircraft with an `N` number.
- **Access:** a search form with no account; data updated every working day.
- **Nuances:**
  - Since 28.03.2025 a private owner may ask the FAA not to show their name and
    address
    ([FAA](https://www.faa.gov/newsroom/faa-moves-protect-aircraft-owners-private-information)).
    A trade publication reports that records of corporate aircraft go blank too
    ([avi-go](https://avi-go.com/news/articles/49079cf6e62fa20695b33d7b00b93c6c)).
    A blank field does not mean there is no owner.
  - A US government notice stands under the form: use of the system is monitored
    and recorded.
- **Not checked:** the search itself; what a record with a withheld owner shows.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### G-INFO — United Kingdom

**Not checked** · [`caa.co.uk`, G-INFO](https://www.caa.co.uk/aircraft-register/g-info/search-g-info/) ·
UK Civil Aviation Authority (CAA)

- **Why:** the recorded owner, operator, serial number and the ICAO address by
  which the aircraft is looked up in a tracker.
- **Access:** free, no account.
- **Nuances:**
  - Registration does not confirm legal title, as the custodian itself says
    ([field descriptions](https://caa.co.uk/aircraft-register/g-info/what-do-the-data-fields-mean)).
  - On 27.12 `G-XLEA` gave a record as at 24.12.2026: owner British Airways,
    status "Chartered", ICAO address 40688B, two mortgage entries.
  - The owner's address may be out of date; for a de-registered aircraft the owner
    stays as it was on the day of de-registration.
- **Not checked:** the registration history; the advanced search, including by
  owner.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Civil aircraft register of Ukraine

**Not checked** · [`avia.gov.ua`](https://avia.gov.ua/state-civil-aircraft-register-of-ukraine/) ·
State Aviation Administration of Ukraine

- **Why:** whether an aircraft with a `UR` mark is recorded in the Ukrainian
  register.
- **Access:** unknown: on 27.12 the page answered "403 Forbidden".
- **Not checked:** everything, including whether the register is published during
  martial law and whether it holds the owner.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Vessel trackers

> [!NOTE]
> A tracker gathers signals from many receivers, so two trackers may show
> different things. A gap in one of them may be a gap in its receivers and not a
> switched-off AIS
> ([Signal & Shadow, 2026](https://signalandshadow.io/p/maritime-osint-vessel-tracking-investigation-guide)).

### MarineTraffic

**Not checked** · `marinetraffic.com` · private company

- **Why:** where a vessel is now and the route it took.
- **Access:** the map needs no account. The past track is free for one day, 7 days
  on the Essential plan, up to 5 years on Enterprise
  ([custodian](https://support.marinetraffic.com/en/articles/9552727-display-vessel-past-track-on-the-live-map)).
- **Nuances:**
  - A gap of more than 3 hours is drawn as a dashed line: the route was not
    observed on that stretch.
  - History costs money, so without payment the track is saved on the day it is
    seen.
  - On 27.12 a Cloudflare check stood before the site, and no query was run.
- **Not checked:** whether the terms allow the data in a commissioned report; what
  is visible about the owner without payment.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### VesselFinder

**Not checked** · [`vesselfinder.com`](https://www.vesselfinder.com/) · private company

- **Why:** a second independent source of AIS next to MarineTraffic; changes of
  flag on the vessel's card.
- **Access:** the card and the map need no account. The archive since 2009 is on
  request and paid ([custodian](https://www.vesselfinder.com/historical-ais-data)).
- **Nuances:**
  - On 27.12 the card for `9811000` (EVER GIVEN) showed the flag of Liberia since
    September 2026 and Panama before that. The owner, manager and port calls are
    closed.
  - Free access gives no right to use the data for the benefit of third parties,
    and a business may use it only internally
    ([terms](https://www.vesselfinder.com/terms)). For a commissioned report this
    has to be cleared with the custodian.
- **Not checked:** the depth of the free track; Bellingcat's guide says one day.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Global Fishing Watch

**Not checked** · [`globalfishingwatch.org`](https://globalfishingwatch.org/) · non-profit

- **Why:** a vessel's long history without payment: track, port visits, encounters
  with other vessels and likely AIS switch-offs.
- **Access:** free; some functions need registration. By Bellingcat's guide, the
  map holds data from 2012; the custodian shows a vessel's risk signs, AIS
  switch-offs among them, from 2020.
- **Nuances:**
  - It was built to monitor fishing, so cargo vessels may be described less fully
    (an assumption).
  - A "switch-off" here is an algorithm's conclusion, not a fact: the custodian
    writes "likely".
  - Non-commercial use only
    ([terms](https://globalfishingwatch.org/?p=1592)); commissioned work needs an
    arrangement with the custodian.
- **Not checked:** a search for a cargo vessel by IMO number; what is visible
  without registration.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Aircraft trackers

For identification only: these services are not used in a commissioned check
([method/flow.md](../method/flow.md#2--discovery-from-the-trace)).

### ADS-B Exchange

**Not checked** · [`globe.adsbexchange.com`](https://globe.adsbexchange.com/) · owned by JETNET

- **Why:** aircraft that other services do not show: the custodian says it does not
  filter or hide flights, and GIJN recommends it for that reason.
- **Access:** the map needs no account. History since March 2020 is in the paid
  subscription, for personal use only
  ([custodian](https://store.adsbexchange.com/products/monthly-ad-free-adsbexchange-subscription)).
- **Nuances:**
  - Receivers are run by volunteers: where there are few, an aircraft is not seen.
    In Africa and South America Flightradar24 and FlightAware see more
    ([GIJN, 2023](https://gijn.org/resource/planespotting-an-updated-guide-to-tracking-aircraft-around-the-world/)).
  - It shows no departure or arrival airports and no flight number, only the call
    sign
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/ads-b-exchange)).
- **Not checked:** the depth of free history: guides say 7 days or a month, the
  custodian gives no figure. On 27.12 the map did not load in the AI's browser.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Flightradar24

**Not checked** · [`flightradar24.com`](https://www.flightradar24.com/) · Flightradar24 AB

- **Why:** an aircraft's flights by registration mark, with airports and times.
- **Access:** 7 days of history with no account; 90 days, a year and three years on
  paid plans ([custodian](https://www.flightradar24.com/premium/)).
- **Nuances:**
  - It hides aircraft on request, military ones among them. An aircraft missing
    here proves nothing.
  - On 27.12 `G-XLEA` gave 10 flights for 20–26 December and the ICAO address
    40688B, the same as in G-INFO. This is how a register entry is tied to a trace.
  - The route comes from the schedule and may be wrong; outside coverage the
    position is an estimate
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/flightradar24)).
  - Free access is for personal non-commercial use only
    ([terms](https://www.flightradar24.com/terms-of-service)).
- **Not checked:** what the service shows in place of a hidden aircraft.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### OpenSky Network

**Not checked** · [`opensky-network.org`](https://opensky-network.org/) · non-profit, Switzerland

- **Why:** an archive of raw signals against which another tracker's result is
  checked.
- **Access:** by GIJN's guide, an aircraft's history for 30 days is open; the longer
  archive is for research queries.
- **Nuances:** the licence covers only non-profit research and education; a
  commercial organisation needs written permission
  ([terms](https://opensky-network.org/about/terms-of-use)).
- **Not checked:** whether volunteer identification falls under this licence; what
  is visible without an account.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Entry format

Each source is described as:

- date of checking (or "Not checked"), address, custodian
- **Why:** what answer it gives
- **Access:** free, account, payment, depth of history
- **Nuances:** pitfalls and limits that change the action or the conclusion
- **Not checked:** what remains unestablished

[↑ Top](#registries-and-databases-vessels-and-aircraft)
