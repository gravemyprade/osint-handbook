# Tools

[README](../README.md) · [Українська](../uk/method/tools.md)

A tool shortens the way to a lead. It does not decide whether something may be collected,
whether the material is genuine, or whether what was found belongs to the subject. Those
three decisions stay in [admissibility.md](admissibility.md),
[verification.md](verification.md) and [attribution.md](attribution.md). What follows is a
small set tied to the steps of [flow.md](flow.md), not a catalogue. Tools used only within
a stated limit are listed [separately](#tools-to-use-with-caution).

Prices, versions and terms change: check them on the tool's site before use.

<details>
<summary><b>Contents</b></summary>

- [Rules for every tool](#rules-for-every-tool)
- [Which tool at which step](#which-tool-at-which-step)
- [Verifying the material](#verifying-the-material)
  - [ExifTool](#exiftool)
  - [Google Lens](#google-lens)
  - [TinEye](#tineye)
  - [InVID-WeVerify](#invid-weverify)
- [Place](#place)
  - [Google Earth](#google-earth)
  - [Overpass Turbo](#overpass-turbo)
- [Time](#time)
  - [SunCalc](#suncalc)
- [Satellite imagery](#satellite-imagery)
  - [Copernicus Browser](#copernicus-browser)
  - [NASA FIRMS](#nasa-firms)
- [Username, number, email](#username-number-email)
  - [Maigret](#maigret)
  - [phonenumbers](#phonenumbers)
  - [Have I Been Pwned](#have-i-been-pwned)
- [Domains and websites](#domains-and-websites)
  - [ICANN Lookup](#icann-lookup)
  - [crt.sh](#crtsh)
  - [urlscan.io](#urlscanio)
- [Telegram](#telegram)
  - [Telegago](#telegago)
  - [Export in Telegram Desktop](#export-in-telegram-desktop)
- [Links and capture](#links-and-capture)
  - [Maltego](#maltego)
  - [Wayback Machine](#wayback-machine)
  - [SingleFile](#singlefile)
- [Tools to use with caution](#tools-to-use-with-caution)
  - [WhatsMyName and Blackbird](#whatsmyname-and-blackbird)
  - [PhoneInfoga](#phoneinfoga)
  - [Truecaller and Getcontact](#truecaller-and-getcontact)
  - [Holehe and similar tools](#holehe-and-similar-tools)
  - [TGStat](#tgstat)
  - [FotoForensics](#fotoforensics)
  - [SpiderFoot](#spiderfoot)
  - [archive.today](#archivetoday)
  - [Face search and services built on breaches](#face-search-and-services-built-on-breaches)
- [Entry format](#entry-format)

</details>

---

## Rules for every tool

- **Output is a lead.** A tool stands where an aggregator stands
  ([sources.md](sources.md#why-an-aggregator-is-not-evidence)): it shows where to look.
  The conclusion rests on the page, file or record opened separately, and only a [shared
  identifier](attribution.md#the-rule) ties a person to them.
- **A zero is tested.** Before "nothing found", the same tool is run on something it is
  certain to find ([the control query](verification.md#the-control-query)). A module whose
  source has changed may answer the same way as an empty database.
- **What is entered goes to the operator.** A photo, coordinates, a number or a username
  entered in a web service leaves the machine. Case material that cannot be shown to an
  outsider is not uploaded to one; where a local tool exists, it is used.
- **Visibility outweighs convenience.** The order is set by
  [2a](flow-identification.md#2a--the-subject-may-be-looking-back). Where a service is
  known to notify the subject, the step is not taken.
- **The track decides what is admissible.** That a tool can do something does not permit
  it in a commissioned check ([admissibility.md](admissibility.md#two-tracks-kept-apart)).
  Services from Russia or Belarus, or under sanctions, follow
  [sources.md](sources.md#why-an-aggregator-is-not-evidence).
- **In the case notes:** the tool, its version, the date, the query, and what was opened
  as a result.

[↑ Top](#tools)

---

## Which tool at which step

| Step | Question | Tools |
|---|---|---|
| [Preparation](flow.md#preparation) | Will the query itself give the researcher away | An isolated environment, before anything in this file is first run |
| [1](flow.md#1--intake-and-verification-of-the-material) | Where the material comes from and whether it is intact | ExifTool, Google Lens, TinEye, InVID-WeVerify |
| [1](flow.md#1--intake-and-verification-of-the-material) | Where this is | Google Earth, Overpass Turbo, Copernicus Browser |
| [1](flow.md#1--intake-and-verification-of-the-material) | When this is | SunCalc, Copernicus Browser, NASA FIRMS |
| [2](flow.md#2--discovery-from-the-trace) | Where else this trace appears | Maigret, phonenumbers, Have I Been Pwned, Telegago |
| [2](flow.md#2--discovery-from-the-trace) | What stands behind a website | ICANN Lookup, crt.sh, urlscan.io |
| [4](flow.md#4--decision-point-does-it-attach-to-the-subject) | What is linked to what, and what confirms it | Maltego |
| Throughout | [Preserving](sources.md#preservation) what is cited | Wayback Machine, SingleFile, export in Telegram Desktop |

The table has only the main ones. [Tools to use with caution](#tools-to-use-with-caution)
are taken when a main one was not enough, and within the limits named in the entry.

[↑ Top](#tools)

---

## Verifying the material

### ExifTool

[`exiftool.org`](https://exiftool.org/) · Phil Harvey · both tracks

- **Why:** reading the metadata of a photo, video or document: camera, date, coordinates.
- **Access:** free, command line, runs locally. On 30.12.2026 the version was 13.71 of
  23.12.2026; the Ubuntu package is older, 12.76.
- **Nuances:**
  - The file does not leave the machine. Online metadata viewers require an upload.
  - Most platforms strip metadata, so an empty result for a file from social media says
    nothing about the original.
  - Metadata can be changed. ExifTool shows what is written in the file but does not
    confirm that it is true
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/exiftool)). In a
    test photo the date and coordinates were rewritten with one command, and it showed the
    new ones without a warning.
  - `FileModifyDate` is the time of the copy on the disk, not of the shot.

[↑ Top](#tools)

### Google Lens

[`lens.google.com`](https://lens.google.com/) · Google, United States · both tracks

- **Why:** finding where else this frame appears, and recognising a building or an object
  in it.
- **Access:** free.
- **Nuances:**
  - "Visual matches" means similar, "Exact matches" means the same frame. These are
    different answers ([Google](https://support.google.com/websearch/answer/13687889)).
  - It recognises little-known places less well
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/google-lens)).
  - The image goes to Google. The Visual Search History setting is off by default, but the
    help page speaks of the apps and of signed-in use
    ([Google](https://support.google.com/websearch/answer/14601082)). It does not say what
    remains after a search on the website.

[↑ Top](#tools)

### TinEye

[`tineye.com`](https://tineye.com/) · TinEye, Canada · both tracks

- **Why:** finding copies of the same image and an earlier publication.
- **Access:** free for non-commercial use, up to 100 searches a day and 300 a week
  ([TinEye](https://help.tineye.com/article/240-is-there-a-limit-to-how-many-searches-i-can-do)).
  For commercial work, and so for commissioned work, there is a [paid
  version](https://help.tineye.com/article/241-can-i-use-tineye-for-commercial-purposes-or-high-volume-searching).
- **Nuances:**
  - The uploaded image is not kept, in [the service's own
    words](https://help.tineye.com/article/244-does-tineye-keep-images-i-upload-during-a-search).
  - Some sites, such as Instagram, may not be indexed. A zero means "not in the index",
    not "the frame is new".
  - Before the results the site may ask you to confirm that you are human. That is not a
    result yet.

[↑ Top](#tools)

### InVID-WeVerify

[browser extension](https://bellingcat.gitbook.io/toolkit/more/all-tools/invid) · AFP
Medialab · both tracks

- **Why:** splitting a video into key frames and passing them to a reverse search.
- **Access:** free. The detector of generated images, the voice check and the WACZ archive
  need registration; some functions are for journalists, fact-checkers and researchers
  ([extension
  page](https://chromewebstore.google.com/detail/fake-news-debunker-invid/mhccpoafgdgbhnjfhkcmgknndkeenfhe),
  version 0.93).
- **Nuances:**
  - A "was it generated" score is a hint: Bellingcat reports false results in both
    directions.
  - Error level analysis shows a difference in compression, not the fact of editing:
    "white does not mean modified"
    ([FotoForensics](https://fotoforensics.com/tutorial-mistakes.php)).
  - Some of the functions for X do not work.
  - Some processing runs on outside servers, the voice and deepfake checks among them: the
    material leaves the machine
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/invid)).

[↑ Top](#tools)

---

## Place

### Google Earth

[`earth.google.com`](https://earth.google.com/) · Google, United States · both tracks

- **Why:** comparing landmarks and terrain, viewing imagery from other years and street
  panoramas.
- **Access:** web version in the browser. Google ends downloads of the desktop application
  on 25.06.2027; the archive of satellite imagery in the web version is the same
  ([Google](https://mapsplatform.google.com/resources/blog/moving-from-the-google-earth-desktop-app-to-the-web-whats-happening-and-when/)).
- **Nuances:**
  - Recency and resolution depend on the place, and some areas are blurred
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/google-earth-pro)).
  - The date on the screen is not always the day of the shot. For a mosaic, "Imagery Date"
    shows the earliest date of the range, and on the historical imagery slider a date
    means "no later than"; 3D has no date
    ([Google](https://support.google.com/earth/answer/6327779)). The notes record the date
    and the mode in which it is seen.

[↑ Top](#tools)

### Overpass Turbo

[`overpass-turbo.eu`](https://overpass-turbo.eu/) · Martin Raifer, OpenStreetMap data · both tracks

- **Why:** finding every place where the objects in the frame stand near each other: a
  bridge, a railway line, a filling station of a given chain.
- **Access:** free, in the browser; the query is written in Overpass QL or with the wizard
  ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/overpass-turbo)).
- **Nuances:**
  - Volunteers enter the data and its completeness varies. An object missing from the
    database does not rule a place out.
  - A point on the map is not yet an object on the ground. A query for metro stations in
    Kyiv gave 53, and 52 with the tag of a working station: the extra one is only under
    construction. The tags are read, not the count.
  - A query over a large area may time out. That is a failure, not a zero.
  - A match gives a list of places. The point is established by two independent features
    ([step 1](flow.md#1--intake-and-verification-of-the-material)).

[↑ Top](#tools)

---

## Time

### SunCalc

[`suncalc.org`](https://www.suncalc.org/) · Torsten Hoffmann, Germany · both tracks

- **Why:** checking whether the direction and length of a shadow fit the claimed place,
  date and hour.
- **Access:** free, no account.
- **Nuances:**
  - It does not give a place from a shadow: candidates are tested one by one
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/suncalc)).
  - For a known place, "Reverse Calculation" takes the sun's altitude and azimuth and
    lists dates and times over 3, 6 or 12 months.
  - Example: Maidan Nezalezhnosti, 21.06.2026, 12:00, an object of 10 m — a shadow of 5.63
    m; a separate calculation gave 5.64 m. The site sets the time zone itself but labels
    the place inaccurately, so the coordinates are checked.
  - The error comes from the frame: the shadow and the object are rarely at a right angle
    to the camera.
  - Different dates can give the same shadow: for the sun's position from this example the
    site named 15 days in a row, 21.06–05.07. The list started from the chosen date, while
    by calculation the days from 7 to 20 June fit just as well, so the search runs both
    before and after it. This tests a hypothesis and does not prove it.

[↑ Top](#tools)

---

## Satellite imagery

### Copernicus Browser

[`browser.dataspace.copernicus.eu`](https://browser.dataspace.copernicus.eu/) · Copernicus programme, EU · both tracks

- **Why:** seeing how a place changed between two dates: construction, fire, large-scale
  destruction.
- **Access:** free. Without an account there is a "Use anonymously" button, but it means
  consent to recaptcha.net cookies and to the collection of personal data. Timelapse and
  analytical download need an account.
- **Nuances:**
  - Sentinel-2 gives 10 m per pixel and passes every 5–6 days: a building is visible, a
    person or a car is not
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/sentinal-hub-playground)).
  - Clouds cover the image. The date is taken from the pass, not from the day of the
    search.
  - EO Browser, which older guides recommend, was closed on 20.03.2026
    ([Planet](https://community.planet.com/product-updates/important-update-sunset-of-eo-browser-and-sentinel-hub-dashboard-6426)).

[↑ Top](#tools)

### NASA FIRMS

[`firms.modaps.eosdis.nasa.gov`](https://firms.modaps.eosdis.nasa.gov/) · NASA, United States · both tracks

- **Why:** checking whether satellites recorded heat in this place on this day.
- **Access:** free, no account; data usually within three hours.
- **Nuances** (from
  [Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/nasa-firms)):
  - A point is the centre of a 375 m or 1 km pixel, not the location of the fire.
  - Heat does not state its cause. Factories, hot metal and gas flares give false points.
  - Clouds and short fires between passes give a zero.
  - The "24HRS" button counts from 00:00 UTC of the previous day, that is, up to 48 hours.
    For a single day the date is set in the calendar.

[↑ Top](#tools)

---

## Username, number, email

### Maigret

[`pypi.org/project/maigret`](https://pypi.org/project/maigret/) · Soxoj · both tracks; in a commissioned check within [admissibility.md](admissibility.md)

- **Why:** checking on which sites this username and its variants are taken.
- **Access:** free, installed locally. On 30.12.2026 the version was 0.6.7 of 21.11.2026.
- **Nuances:**
  - Requests go from the researcher's own address to every site checked, and each site
    receives the username. The program can work through a proxy or Tor.
  - A match says the username is taken, not by whom. In Bellingcat's own test, a search
    for their username returned someone else's account
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/maigret)).
  - The "Interests" and "Countries" lines come from the sites' tags. They say nothing
    about the person.
  - By default it checks the 500 most visited sites, not all of them: the database it
    downloaded on 30.12.2026 has 32,109.
  - At the end it prints the share of errors, and the report is not read without it. From
    a network where most sites were closed, 79% of the requests failed, and the report
    simply showed one account.
  - The `--ai` mode sends the report to an external model, so the limits in
    [ai-workflow.md](ai-workflow.md#rules) apply. The Telegram bot searches on someone
    else's server and sees the account of whoever searches; it is not used for a case.

[↑ Top](#tools)

### phonenumbers

[`pypi.org/project/phonenumbers`](https://pypi.org/project/phonenumbers/) · Google's libphonenumber for Python · both tracks

- **Why:** bringing a number to international format and learning its country and original
  operator, before searching for it in quotation marks in search engines.
- **Access:** free, runs locally; the number goes nowhere.
- **Nuances:**
  - Where a number can be moved to another operator ([in Ukraine it
    can](https://itc.ua/ua/novini/v-ukrayini-zaprovadyly-novi-pravyla-perenesennya-nomera-termin-do-2-h-godyn-ta-legshe-skasuvannya/)),
    the library gives the original operator, not the current one
    ([FAQ](https://chromium.googlesource.com/external/libphonenumber/+/refs/heads/codeowners_config/FAQ.md)).
    There will be no warning: version 9.0.46 treats Ukraine as a country where numbers are
    not moved.
  - "Valid" means the right range. It does not say whether the number has been issued to
    anyone: an invented 099 number of nothing but zeros passed as a valid Vodafone number.
  - The library assigns a +7 949 number to Russia, although that code was given to an
    operator in occupied Donetsk
    ([UP](https://www.pravda.com.ua/eng/news/2022/05/7/7344671/)). A number's country does
    not say where the person is.
  - It does not name the owner. Services that show how others have labelled a number are
    among the [tools to use with caution](#truecaller-and-getcontact).

[↑ Top](#tools)

### Have I Been Pwned

[`haveibeenpwned.com`](https://haveibeenpwned.com/) · Troy Hunt, Australia · identification; in a commissioned check, [with consent or for the client's own domain](admissibility.md#what-stays-out-of-a-commissioned-check)

- **Why:** learning whether an address appears in a breach, and of which service.
- **Access:** searching on the site is free, the API is paid.
- **Nuances** (from
  [Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/have-i-been-pwned)):
  - It shows the name of the breach and the types of data, not the data. This is the fact
    of a breach, not its content.
  - Sensitive breaches are hidden, and an owner can remove an address from the results. So
    a zero does not mean "there was none".
  - An address may be listed for a service the person never used.
  - For a control query the [API documentation](https://haveibeenpwned.com/API/v3) gives a
    test address, `account-exists@hibp-integration-tests.com`, with the Adobe breach. It
    is an address for the API; the documentation does not mention the site's own search.

[↑ Top](#tools)

---

## Domains and websites

### ICANN Lookup

The entry is in the [international file](../registries/international.md#icann-lookup).
Here it answers when and through whom the site's domain was registered.

[↑ Top](#tools)

### crt.sh

[`crt.sh`](https://crt.sh/) · Sectigo · both tracks

- **Why:** seeing the certificates issued for a domain and, through them, subdomains and
  dates.
- **Access:** free, no account. No request goes to the subject's site.
- **Nuances:**
  - It is unstable: in May 2026 the operator wrote of daily failures and a rebuild of the
    database ([Sectigo](https://groups.google.com/g/crtsh/c/PsNhy2WVXhg)). An error or an
    empty page is not a zero.
  - A certificate says that the name existed, not who owns it.
  - A certificate for `*.domain` names no subdomains. Of the four current certificates of
    `naftogaz.com` one is of this kind, so a list of subdomains may be incomplete.

[↑ Top](#tools)

### urlscan.io

[`urlscan.io`](https://urlscan.io/) · urlscan GmbH, Germany · both tracks

- **Why:** seeing what a site loads and what it connects to, without opening it directly.
- **Access:** manual scanning is free. Without an account the search of existing scans
  shows only the last 30 days, so a zero there means "not scanned this month".
- **Nuances:**
  - Existing scans are searched first. A new scan visits the site, and the owner may
    notice it
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/urlscan)).
  - A scan is public by default. "Unlisted" is visible to the service's paying clients;
    only "Private" is limited to the author
    ([urlscan](https://urlscan.io/blog/2022/07/27/scan-visibility-best-practices/)).
  - A shared IP address or delivery network does not link two owners.

[↑ Top](#tools)

---

## Telegram

*Identification only. In a commissioned check, only the subject company's own official
channel ([admissibility.md](admissibility.md#two-tracks-kept-apart)).*

### Telegago

[description and address](https://bellingcat.gitbook.io/toolkit/more/all-tools/telegago) ·
a custom search built on Google; who runs it has not been established · identification
only

- **Why:** searching Telegram's public content for a username, number or phrase without an
  account.
- **Access:** free.
- **Nuances:** the query goes to Google. It sees only what Google has indexed, and
  channels more often than single messages. Some links are hidden from EU addresses. A
  zero here is weak. "2 days ago" in the results is not the date of a post: a post of
  26.04.2021 was labelled so. The date is taken from the post itself.

[↑ Top](#tools)

### Export in Telegram Desktop

[`telegram.org`](https://telegram.org/blog/export-and-more) · Telegram

- **Why:** saving a chat or channel with message dates and files, instead of a series of
  screenshots.
- **Access:** free, built into the application; JSON or HTML format.
- **Nuances:** an account is needed, so only a working one, separate from the personal
  one. A private chat can be exported only by someone who is in it, and others may see
  that membership. The copy shows what that account saw at that moment: anything deleted
  earlier is not in it. The owner of a channel or group can [restrict saving
  content](https://telegram.org/blog/protected-content-delete-by-date-and-more), so the
  first thing to check is whether the export is available. The file's hash is taken
  immediately after the export.

[↑ Top](#tools)

---

## Links and capture

### Maltego

[`maltego.com`](https://www.maltego.com/) · Maltego Technologies, Germany · both tracks

- **Why:** the case graph: entities, links, and what confirms each link.
- **Access:** the free plan has limits: 10,000 entities per graph, 24 results per
  transform, 200 credits a month
  ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/maltego)). The Entry
  plan is 3,000 euros a year ([pricing](https://www.maltego.com/pricing/)). Community
  Edition, which is part of the free plan, may be used commercially
  ([Maltego](https://www.maltego.com/maltego-faq)).
- **Nuances:**
  - A line on a graph looks the same for what is proven and what is assumed. Each one
    carries a source and a [state of the
    statement](verification.md#three-states-of-a-statement).
  - An automatic transform sends the entity to a data source. A graph drawn by hand
    contacts nothing.
  - 24 results is the plan's limit, not the full output.

[↑ Top](#tools)

### Wayback Machine

The entry is in the [international file](../registries/international.md#wayback-machine).
Here it is needed twice: to find an earlier state of a page, and to save a cited page with
a third party that records its own date. A saved copy is public.

[↑ Top](#tools)

### SingleFile

[browser extension](https://addons.mozilla.org/en-US/firefox/addon/single-file/) · gildas
· both tracks

- **Why:** saving a page as one HTML file in the form in which it is seen.
- **Access:** free, open source. On 30.12.2026 the version was 1.52.0.
- **Nuances:** the page has to be opened first, so the site sees the visit. The extension
  has access to data on all sites, so it is installed only in a working browser profile.
  The file stays local, and there is no third party to attest the date. SHA-256 is taken
  at once and, where the page is public, a second copy is made in the Wayback Machine. For
  legal use this is not enough ([sources.md](sources.md#preservation)).

[↑ Top](#tools)

---

## Tools to use with caution

These tools appear in almost every collection. Each has a limit, and without it the tool
is not used. As of 02.01.2027.

### WhatsMyName and Blackbird

[`github.com/WebBreacher/WhatsMyName`](https://github.com/WebBreacher/WhatsMyName) · both tracks; in a commissioned check within [admissibility.md](admissibility.md)

- **Why:** one more list of sites where a username may be taken, when Maigret has given
  nothing.
- **Caution:**
  - The WhatsMyName project closed on 09.11.2026 and its data is frozen at 691 sites
    ([announcement](https://github.com/WebBreacher/WhatsMyName)). Blackbird runs on the
    same data, and its code has not changed since July 2025
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/blackbird)).
  - A match is only a lead: the username may belong to someone else. A zero means nothing:
    a site may have changed after the data was frozen.

[↑ Top](#tools)

### PhoneInfoga

[`github.com/sundowndev/phoneinfoga`](https://github.com/sundowndev/phoneinfoga) · sundowndev · both tracks; in a commissioned check within [admissibility.md](admissibility.md)

- **Why:** a number's country and operator, ready-made queries for search engines.
- **Caution:**
  - According to its author, [no longer
    maintained](https://github.com/sundowndev/phoneinfoga): bugs will not be fixed. For
    format and operator, [phonenumbers](#phonenumbers) is used.
  - The number goes to external APIs and search engines.
  - Output is only a lead. A zero means nothing: a source may have changed while the
    program has not.

[↑ Top](#tools)

### Truecaller and Getcontact

[Truecaller](https://truecallercare.freshdesk.com/support/solutions/articles/81000392345-what-is-who-viewed-my-profile-)
· [Getcontact](https://getcontact.com/privacy) · the subject's number: in neither track

- **Why:** seeing how the researcher's own number is labelled in other people's phones,
  and what it gives away.
- **Caution:**
  - **The subject's number is not searched here.** The owner may learn of the search:
    [Truecaller](https://truecallercare.freshdesk.com/support/solutions/articles/81000392345-what-is-who-viewed-my-profile-),
    [Getcontact](https://getcontact.com/privacy). Where a service is known to show this,
    [the step is not
    taken](flow-identification.md#step-2-identification-only-tier-3-and-three-levels).
  - Both build their database from other people's phone books. A label is someone's
    opinion of a number, not the owner's name.
  - Getcontact, when allowed to read contacts, [uploads
    them](https://getcontact.com/privacy), so it is installed only on a working device
    with no contacts.

[↑ Top](#tools)

### Holehe and similar tools

[`pypi.org/project/holehe`](https://pypi.org/project/holehe/) · megadose · identification only

- **Why:** learning on which platforms an address is registered.
- **Caution:**
  - They check an address through the platforms' registration, sign-in and recovery forms.
    That is [Tier
    3](flow-identification.md#step-2-identification-only-tier-3-and-three-levels) with all
    its limits, not a passive search, although the
    [description](https://github.com/megadose/holehe) says the owner is not notified.
  - Under the rule a recovery form is not taken past the point of disclosure. Here the
    program, not the researcher, decides where to stop, and requests go to more than a
    hundred sites at once. The `-NP` flag switches the recovery modules off.
  - The address also goes to the forms of the Russian ok.ru and Rambler; with `-NP` only
    Rambler remains. The program contacts mail.ru too, but a bug in the code means the
    address is not sent, so the reply from there says nothing (from the code of version
    1.61).
  - On start the program installs a newer version by itself if there is one, and stops.
    The case notes record the version the run was actually made with (from the same code).
  - The last release was in 2022. The platforms may have changed their forms since, so a
    zero means nothing.

[↑ Top](#tools)

### TGStat

[description](https://bellingcat.gitbook.io/toolkit/more/all-tools/tgstat) · an
entrepreneur in Russia · identification; in a commissioned check, only the subject
company's own official channel

- **Why:** seeing the general statistics of a channel already known.
- **Caution:**
  - The operator is in Russia, so no account and no payment, under
    [sources.md](sources.md#why-an-aggregator-is-not-evidence). Without signing in only
    the channel's "Summary" is visible; subscribers, citations and reach are closed
    ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/tgstat)). Whether
    channel search works without signing in has not been established.
  - Visitors' data is collected automatically and may be passed to Russian government
    bodies ([Bellingcat](https://bellingcat.gitbook.io/toolkit/more/all-tools/tgstat)).
    The site is opened only from the working environment.
  - The figures are a hint. The channel itself is cited, not TGStat.

[↑ Top](#tools)

### FotoForensics

[`fotoforensics.com`](https://fotoforensics.com/faq.php) · Hacker Factor, United States · both tracks, only images that are already public

- **Why:** error level analysis and metadata of an image that is already openly available.
- **Caution:**
  - [An uploaded photo is public](https://fotoforensics.com/faq.php) and is kept for at
    least three months and possibly indefinitely. Case material is not uploaded here:
    metadata is read by [ExifTool](#exiftool) on one's own machine.
  - A difference in compression does not prove editing: "white does not mean modified"
    ([FotoForensics](https://fotoforensics.com/tutorial-mistakes.php)).

[↑ Top](#tools)

### SpiderFoot

[`github.com/smicallef/spiderfoot`](https://github.com/smicallef/spiderfoot) · Steve Micallef · both tracks, only a domain and only passive modules chosen by name

- **Why:** querying open sources about a domain in one run.
- **Caution:**
  - A broad automatic scanner collects more than the question needs ([What is
    sufficient](admissibility.md#three-questions-before-collecting)). It is not given a
    person, username, email or number, although it accepts them.
  - Some modules are active, port scanning among them. On the command line, with no choice
    every module is enabled (from the code of the fork spiderfoot-ng 4.4.10).
  - The passive mode goes beyond the domain too: it turns the domain's name and the
    addresses and names it finds into usernames and searches for accounts under them
    (`sfp_accounts`), and checks the domain and email addresses against dumps
    (`sfp_psbdmp`). So modules are enabled by name (`-m`), and only those that answer the
    question about the domain, such as `sfp_crt` (from the same code).
  - **An empty reply is not "there is nothing".** The last release was in 2022, so a
    module whose source has changed may return nothing
    ([review](https://guptadeepak.com/recon-atlas/tool/spiderfoot/)). In the fork
    spiderfoot-ng 4.4.10 dozens of modules log an empty reply from a source as "nothing
    found", not as a failure (from the code).
  - Each result is opened at its source.

[↑ Top](#tools)

### archive.today

[review](https://signpost.news/2026-03-10/Technology_report) · who runs it has not been
established · both tracks; in a commissioned check, [only a hint where to
look](admissibility.md#two-tracks-kept-apart)

- **Why:** learning that a page existed and what to look for on it, when the [Wayback
  Machine](#wayback-machine) has no copy.
- **Caution:**
  - A copy is a hint, not evidence. English Wikipedia abandoned the service in February
    2026: it ran a DDoS attack on someone else's blog, and some copies had been altered
    ([Signpost](https://signpost.news/2026-03-10/Technology_report)). An archive that
    changes copies attests nothing.
  - What is seen is confirmed by a copy in another archive or by [one's own
    capture](sources.md#preservation) of the live page. With neither, a statement does not
    rest on this copy.
  - In a commissioned check the service only suggests where to look and does not go into
    the report as a source. The operator is unknown, so this is an
    [exception](admissibility.md#two-tracks-kept-apart) to the rule.
  - The site used visitors' computers for the attack
    ([Signpost](https://signpost.news/2026-03-10/Technology_report)), so it is opened only
    in an isolated environment. For copies of one's own there are the Wayback Machine and
    [SingleFile](#singlefile).

[↑ Top](#tools)

### Face search and services built on breaches

The rules for them are in [flow.md](flow.md#2--discovery-from-the-trace) and
[admissibility.md](admissibility.md#what-stays-out-of-a-commissioned-check); no names are
given here, on purpose.

[↑ Top](#tools)

---

## Entry format

- address, who runs it, track
- **Why:** which question it answers
- **Access:** price, account, where it runs
- **Nuances:** what changes the action or the conclusion: visibility, where the input
  goes, typical false output; for tools used only within a limit, **Caution** replaces
  access and nuances

[↑ Top](#tools)
