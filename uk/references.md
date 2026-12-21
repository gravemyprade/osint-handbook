# Література й стандарти

[README](README.md) · [Маршрути](README.md#два-маршрути-через-метод) · [English](../references.md)

Те, на що спирається метод у цьому репозиторії. Перелічено, щоб читач міг
сам перевірити, звідки походить правило.

## Аналітичні стандарти

**ICD 203, Analytic Standards** — Office of the Director of National
Intelligence. Шкала ймовірності й розділення ймовірності та впевненості в
[`method/4-verification.md`](method/4-verification.md) походять звідси.
[dni.gov/files/documents/ICD/ICD-203.pdf](https://www.dni.gov/files/documents/ICD/ICD-203.pdf)

**Richards Heuer, *Psychology of Intelligence Analysis*** — походження
аналізу конкурентних гіпотез, застосованого в
[`method/6-hypotheses.md`](method/6-hypotheses.md). Також класичний розбір когнітивних збоїв, проти
яких метод і існує.
[cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2)

## Доктрина й техніка відкритих джерел

**ATP 2-22.9, Open-Source Intelligence** — публікація Армії США, відкрита.
Доктринальний виклад збору з відкритих джерел: планування, оцінка джерел,
звітність.

**Michael Bazzell, *Open Source Intelligence Techniques*** — стандартний
практичний довідник. Книга працює на рівні прийомів. Межі допустимості в
[`method/2-admissibility.md`](method/2-admissibility.md) мої власні й не походять
із цієї книги.

## Санкційні правила власності

**Revised Guidance on Entities Owned by Persons Whose Property and Interests in
Property Are Blocked** — OFAC, Міністерство фінансів США, Federal Register,
14 серпня 2014 року. Правило 50 відсотків у сукупності, яким користуються
[`method/5-attribution.md`](method/5-attribution.md) і
[`commissioned/5-checklist-legal-entity.md`](commissioned/5-checklist-legal-entity.md).
[govinfo.gov/content/pkg/FR-2014-08-14/pdf/2014-19252.pdf](https://www.govinfo.gov/content/pkg/FR-2014-08-14/pdf/2014-19252.pdf)

**Update of the EU Best Practices for the effective implementation of
restrictive measures** — Рада ЄС, документ 11623/24, 3 липня 2024 року.
Пункт 63 задає критерій власності, яким користується
[`method/5-attribution.md`](method/5-attribution.md); пункт 66 робить його
спростовною презумпцією. Обов'язкової сили не має.
[data.consilium.europa.eu/doc/document/ST-11623-2024-INIT/en/pdf](https://data.consilium.europa.eu/doc/document/ST-11623-2024-INIT/en/pdf)

**UK financial sanctions FAQs** — OFSI, Казначейство Великої Британії. FAQ 4
про сумування часток різних санкційних осіб.
[gov.uk/government/publications/uk-financial-sanctions-faqs](https://www.gov.uk/government/publications/uk-financial-sanctions-faqs)

## Бенефіціарна власність

**Директива (ЄС) 2015/849** про запобігання використанню фінансової системи
для цілей відмивання грошей або фінансування тероризму — Європейський
парламент і Рада, 20 травня 2015 року. Стаття 3(6)(a)(i): частка 25 % плюс
одна акція або частка участі понад 25 % як ознака прямої власності;
використано в [`commissioned/5-checklist-legal-entity.md`](commissioned/5-checklist-legal-entity.md).
[eur-lex.europa.eu/eli/dir/2015/849/oj](https://eur-lex.europa.eu/eli/dir/2015/849/oj/eng)

**Закон України № 361-IX «Про запобігання та протидію легалізації (відмиванню)
доходів, одержаних злочинним шляхом, фінансуванню тероризму та фінансуванню
розповсюдження зброї масового знищення»** — чинна редакція, звірено 18 грудня
2026 року. Стаття 1 частина 1 пункт 30: кінцевий бенефіціарний власник і
ознаки 25%; використано в
[`commissioned/5-checklist-legal-entity.md`](commissioned/5-checklist-legal-entity.md).
[zakon.rada.gov.ua/laws/show/361-20](https://zakon.rada.gov.ua/laws/show/361-20)

## Доступ і збір

**RFC 9309, Robots Exclusion Protocol** — IETF, вересень 2022 року. Розділ 1:
правила не є механізмом авторизації доступу; використано в
[`commissioned/2-what-stays-out.md`](commissioned/2-what-stays-out.md).
[rfc-editor.org/rfc/rfc9309](https://rfc-editor.org/rfc/rfc9309)

**Закон України № 2297-VI «Про захист персональних даних»** — чинна редакція,
звірено 18 грудня 2026 року. Частина 1 статті 7: особливі категорії
персональних даних, зокрема засудження до кримінального покарання; використано
в [`commissioned/4-checklist-person.md`](commissioned/4-checklist-person.md).
[zakon.rada.gov.ua/laws/show/2297-17](https://zakon.rada.gov.ua/laws/show/2297-17)

## Документування й збереження

**Berkeley Protocol on Digital Open Source Investigations** — УВКПЛ ООН і
Human Rights Center, UC Berkeley. Стандарт для матеріалу з відкритих джерел,
призначеного для правових процедур: ланцюг зберігання, збереження,
документування. Згаданий у [`method/3-sources.md`](method/3-sources.md).
[digitallibrary.un.org/record/3973652](https://digitallibrary.un.org/record/3973652)

## Про загальні збірки

Публічні збірки інструментів і порад корисні, щоб дізнатися, що взагалі
існує. Вони написані для контексту, де обмеженням є те, чи можна щось
знайти. Тут обмеженням є те, чи можна це збирати і чи витримає результат
перевірку (див. [`method/2-admissibility.md`](method/2-admissibility.md)). Прийоми з
таких збірок можна використовувати й тут. Те, що збірка містить прийом, не
означає, що він дозволений у конкретному завданні.
