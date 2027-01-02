# Registries and databases: vessels and aircraft

[README](../README.md) · [Українська](../uk/registries/transport.md)

A register says who is recorded as the owner of a vessel or an aircraft; a
tracker says where its signal was. These are different facts: movement does not
prove ownership, and a register entry does not say where the vessel is now. A
tracker does not show who was on board.

> [!IMPORTANT]
> Transport tracking is for identification only. The only tracking allowed in a
> commissioned check is a vessel's AIS history, and only in a sanctions check; a
> specific person's transport is not tracked there
> ([method/admissibility.md](../method/admissibility.md#two-tracks-kept-apart),
> [method/flow.md](../method/flow.md#2--discovery-from-the-trace)). Free access to
> VesselFinder and Global Fishing Watch does not cover commissioned work; an
> arrangement with the custodian is needed; MarineTraffic's terms have not been
> checked. From the aircraft registers, FAA and G-INFO, a commissioned check takes
> only the owner record of an aircraft that concerns the subject of the task,
> without the address where the owner is a person; the aircraft's flights are not
> tracked there. This file
> describes sources and does not change those limits.

**State of this file:** 12 entries, nine checked by hand with a control query. On 28.12:
ITU MARS, FAA, G-INFO, VesselFinder, Global Fishing Watch, Flightradar24. On
02.01.2027: MarineTraffic, ADS-B Exchange, OpenSky. The check
covers that query only; a fact marked (AI) was seen only by the AI.
Access conditions were taken from the custodians' pages on 27.12.2026, and where
the custodian does not state them, from guides, which is said in the entry. In the
other three entries the results dated 27.12 and 28.12 and the facts marked (AI) were obtained by
the AI in a browser and have not been repeated by hand. Such an entry is not cited as a checked source
([method/sources.md](../method/sources.md)).

<details>
<summary><b>Contents</b></summary>

- [What a signal says and what it does not](#what-a-signal-says-and-what-it-does-not)
- [Registers: vessels](#registers-vessels)
  - [ITU MARS — call signs and MMSI](#itu-mars--call-signs-and-mmsi)
  - [Paris MoU — ship inspections](#paris-mou--ship-inspections)
  - [Tokyo MOU — ship inspections](#tokyo-mou--ship-inspections)
  - [State Ship Register of Ukraine](#state-ship-register-of-ukraine)
- [Registers: aircraft](#registers-aircraft)
  - [FAA registry — United States](#faa-registry--united-states)
  - [G-INFO — United Kingdom](#g-info--united-kingdom)
- [Vessel trackers](#vessel-trackers)
  - [MarineTraffic](#marinetraffic)
  - [VesselFinder](#vesselfinder)
  - [Global Fishing Watch](#global-fishing-watch)
- [Aircraft trackers](#aircraft-trackers)
  - [ADS-B Exchange](#ads-b-exchange)
  - [Flightradar24](#flightradar24)
  - [OpenSky Network](#opensky-network)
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
  ([guidance on Iranian oil of 16.04.2025](https://ofac.treasury.gov/media/934236/download)).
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
  It identifies an aircraft only together with the manufacturer and model.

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

**Checked by hand with a control query: 2026-12-28** · [`itu.int`, MARS](https://www.itu.int/en/ITU-R/terrestrial/mars) ·
International Telecommunication Union (ITU), from states' notifications

- **Why:** compare the name, call sign, MMSI and flag in an AIS signal with what
  the state notified to the ITU; see the declared owner without paying.
- **Access:** free, no account; updated daily. Search by name, MMSI, call sign or
  vessel number.
- **Nuances:**
  - On 28.12 the IMO number `9811000` gave 1 record: EVER GIVEN, Liberia, call
    sign A8AB9 and MMSI 636026627 (AI).
  - A missing record means only that the state has not notified the vessel, not
    that it does not exist.
  - The full card has an Owner field: on 28.12 (AI) EVER GIVEN's read Higaki Sangyo
    Kaisha and Luster Maritime S.A. This is the owner as the flag state reported
    it, not proof of title.
  - The Former Ship Name and Former Call Sign fields in that card were empty (AI),
    although the vessel earlier sailed under Panama. A previous flag is looked up
    in another source.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Paris MoU — ship inspections

**Not checked** · [`parismou.org`](https://parismou.org/), the Inspection Data section ·
Paris Memorandum of Understanding on Port State Control; the THETIS database is
run by EMSA

- **Why:** a vessel's inspections, deficiencies and detentions in ports of Europe
  and the North Atlantic. The date and port of an inspection show where the
  vessel was, independently of AIS (a conclusion from the purpose of the
  database; the fields have not been checked).
- **Access:** current detentions
  ([Detentions](https://parismou.org/detentions/)) need no sign-in; whether the
  inspection search does is not established. On 30.12 neither worked: on both
  pages the custodian writes "Due to technical issues".
- **Nuances:**
  - The custodian allows the data to be stored in other systems and passed on only
    with written consent.
  - The EMSA portal with the same inspections asks for a login (28.12, AI). While the
    search is down, the inspection history is taken from
    [Equasis](international.md#equasis), which needs registration. An outage is not
    recorded as "no inspections".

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
  - [Equasis](international.md#equasis) first: it shows the inspection history too.
    Come here only when it has none, and not for a vessel in which interest must
    not be shown.
  - Commissioned work needs permission: the data "should not be used for any
    commercial purposes… without prior permission by the Tokyo MOU".
  - A record shows the vessel's condition at the time of inspection.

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

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Registers: aircraft

The first characters of a registration mark point to the state of registry: `N`
is the United States, `G` the United Kingdom, `UR` Ukraine. The search is run in
that state's register. Two registers are given here, not a full list. Ukraine's
register ([avia.gov.ua](https://avia.gov.ua/state-civil-aircraft-register-of-ukraine/))
answered "403 Forbidden" on 27.12, so it has no entry. The recorded owner is rarely the beneficial owner
([OCCRP](https://www.occrp.org/en/project/russian-asset-tracker/faq-what-is-plane-tracking)).

### FAA registry — United States

**Checked by hand with a control query: 2026-12-28** · [`registry.faa.gov`](https://registry.faa.gov/AircraftInquiry/Search/NNumberInquiry) ·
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
  - On 28.12 `N249BA` gave a record: owner Boeing Aircraft Holding Co, serial
    number 24309.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### G-INFO — United Kingdom

**Checked by hand with a control query: 2026-12-28** · [`caa.co.uk`, G-INFO](https://www.caa.co.uk/aircraft-register/g-info/search-g-info/) ·
UK Civil Aviation Authority (CAA)

- **Why:** the recorded owner, operator, serial number and the ICAO address by
  which the aircraft is looked up in a tracker.
- **Access:** free, no account.
- **Nuances:**
  - Registration does not confirm legal title, as the custodian itself says
    ([field descriptions](https://caa.co.uk/aircraft-register/g-info/what-do-the-data-fields-mean)).
  - On 27.12 (AI) `G-XLEA` gave a record as at 24.12.2026: owner British Airways,
    status "Chartered", ICAO address 40688B, two mortgage entries.
  - The owner's address may be out of date; for a de-registered aircraft the owner
    stays as it was on the day of de-registration.
  - On 28.12 `XLEA`, without "G-", gave an Airbus A380-841, serial number 095.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Vessel trackers

> [!NOTE]
> A tracker gathers signals from many receivers, so two trackers may show
> different things. A gap in one of them may be a gap in its receivers and not a
> switched-off AIS
> ([Signal & Shadow, 2026](https://signalandshadow.io/p/maritime-osint-vessel-tracking-investigation-guide)).

### MarineTraffic

**Checked by hand with a control query: 2027-01-02** · `marinetraffic.com` · private company

- **Why:** where a vessel is now and the route it took.
- **Access:** the map needs no account. The past track is free for one day, 7 days
  on the Essential plan, up to 5 years on Enterprise
  ([custodian](https://support.marinetraffic.com/en/articles/9552727-display-vessel-past-track-on-the-live-map)).
- **Nuances:**
  - A gap of more than 3 hours is drawn as a dashed line: the route was not
    observed on that stretch.
  - History costs money, so without payment the track is saved on the day it is
    seen.
  - Without an account, on 30.12 the EVER GIVEN card (`9811000`) showed the flag, MMSI,
    the ports of the voyage and a track of about a day. Coordinates, owner and port of
    registry are paid, and the last position was 21 hours old.
  - On 30.12 a search by IMO number added other vessels whose MMSI starts with the
    same digits.
    The row marked IMO is the one to take.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### VesselFinder

**Checked by hand with a control query: 2026-12-28** · [`vesselfinder.com`](https://www.vesselfinder.com/) · private company

- **Why:** another receiver network next to MarineTraffic: it may show a stretch
  the other missed; changes of flag on the vessel's card. It is not an independent
  confirmation: both show what the vessel itself transmits, so a false position
  looks the same in both. A port record, an inspection or a satellite image is
  independent.
- **Access:** the card and the map need no account. The archive since 2009 is on
  request and paid ([custodian](https://www.vesselfinder.com/historical-ais-data)).
- **Nuances:**
  - On 27.12 (AI) the card for `9811000` (EVER GIVEN) showed the flag of Liberia since
    September 2026 and Panama before that. The owner, manager and port calls are
    closed.
  - Free access gives no right to use the data for the benefit of third parties,
    and a business may use it only internally
    ([terms](https://www.vesselfinder.com/terms)). For a commissioned report this
    has to be cleared with the custodian.
  - On 28.12 the card for `9811000` showed the name, the flag of Liberia and an
    empty owner field.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Global Fishing Watch

**Checked by hand with a control query: 2026-12-28** · [`globalfishingwatch.org`](https://globalfishingwatch.org/) · non-profit

- **Why:** a vessel's long history without payment: track, port visits, encounters
  with other vessels and likely AIS switch-offs.
- **Access:** on 28.12 the search by IMO worked without registration; the card
  showed the flag, MMSI, call sign and dates of signals (AI). To see port visits,
  encounters and switch-offs, the site asks for an account (AI). By Bellingcat's
  guide, the map holds data from 2012; the custodian shows a vessel's risk signs,
  AIS switch-offs among them, from 2020.
- **Nuances:**
  - It was built to monitor fishing, but cargo vessels are there too.
  - **One vessel can have several records:** a change of flag changes the MMSI and
    splits the history. On 28.12 the IMO number `9811000` gave two records of EVER
    GIVEN: Panama until 15.09.2026 and Liberia from 14.09.2026 (dates: AI). Search by IMO and
    look at every record.
  - A "switch-off" here is an algorithm's conclusion, not a fact: the custodian
    writes "likely".
  - Non-commercial use only
    ([terms](https://globalfishingwatch.org/terms-of-use/)); commissioned work needs an
    arrangement with the custodian.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Aircraft trackers

For identification only: these services are not used in a commissioned check
([method/flow.md](../method/flow.md#2--discovery-from-the-trace)).

### ADS-B Exchange

**Checked by hand with a control query: 2027-01-02** · [`globe.adsbexchange.com`](https://globe.adsbexchange.com/) · owned by JETNET

- **Why:** aircraft that other services do not show: the custodian says it does not
  filter or hide flights, and GIJN recommends it for that reason.
- **Access:** the map needs no account. The custodian sells a subscription with
  history since March 2020, for personal use only
  ([custodian](https://store.adsbexchange.com/products/monthly-ad-free-adsbexchange-subscription)),
  but on 30.12 the history of `G-XLEA` opened without it, back to 11.06.2016.
- **Nuances:**
  - The history has gaps: `G-XLEA` has no day at all for December 2024 and January 2025
    (30.12). An empty day does not mean the aircraft did not fly.
  - Receivers are run by volunteers: where there are few, an aircraft is not seen.
    In Africa and South America Flightradar24 and FlightAware see more
    ([GIJN, 2023](https://gijn.org/resource/planespotting-an-updated-guide-to-tracking-aircraft-around-the-world/)).
  - It shows no departure or arrival airports and no flight number, only the call
    sign
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/ads-b-exchange)).

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### Flightradar24

**Checked by hand with a control query: 2026-12-28** · [`flightradar24.com`](https://www.flightradar24.com/) · Flightradar24 AB

- **Why:** an aircraft's flights by registration mark, with airports and times.
- **Access:** 7 days of history with no account; 90 days, a year and three years on
  paid plans ([custodian](https://www.flightradar24.com/premium/)).
- **Nuances:**
  - It hides aircraft on request, military ones among them. An aircraft missing
    here proves nothing.
  - On 27.12 (AI) `G-XLEA` gave 10 flights for 20–26 December and the ICAO address
    40688B, the same as in G-INFO. This is how a register entry is tied to a trace.
  - The route comes from the schedule and may be wrong; outside coverage the
    position is an estimate
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/flightradar24)).
  - Free access is for personal non-commercial use only
    ([terms](https://www.flightradar24.com/terms-of-service)).
  - On 28.12 `G-XLEA` without payment: British Airways, 7 days of history.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

### OpenSky Network

**Checked by hand with a control query: 2027-01-02** · [`opensky-network.org`](https://opensky-network.org/) · non-profit, Switzerland

- **Why:** an archive of raw signals against which another tracker's result is
  checked.
- **Access:** the [map](https://map.opensky-network.org/) needs no account; the longer
  archive is for research queries. GIJN's guide speaks of 30 days of open history,
  but on 30.12 the map showed one aircraft for the current day only and "No Data
  available" for the six days before. The cause is not established, so an empty day
  does not mean the aircraft did not fly. The aircraft database can no longer be
  searched: the custodian writes that the dataset is out of date (30.12).
- **Nuances:** the licence covers only non-profit research and education; a
  commercial organisation needs written permission. Using the API in a live
  service or automated system needs it even from a non-profit. In publications
  aircraft identifiers must be anonymised, and re-identifying them is prohibited
  ([terms](https://opensky-network.org/about/terms-of-use)). So a
  publication that names a particular aircraft is not built on these data without
  written permission.

[↑ Top](#registries-and-databases-vessels-and-aircraft)

---

## Entry format

Each source is described as:

- date of the last check (or "Not checked"), address, custodian
- **Why:** what answer it gives
- **Access:** free, account, payment, depth of history
- **Nuances:** pitfalls and limits that change the action or the conclusion

[↑ Top](#registries-and-databases-vessels-and-aircraft)
