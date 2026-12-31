---
title: "Terminologie"
---

Woorden lenen waar de markt ze heeft, alleen toevoegen wat de markt mist. De marktterm per object staat bij [het FCD-model](model.md).

## Full Circle Delivery

| Term | Betekenis |
|---|---|
| Full Circle Delivery (FCD) | De term voor het geheel: de hele cirkel rond, niet alleen continuous delivery. Een way of working, geen framework. Niet software development lifecycle. |
| Cirkel | Intent → delivery → product → leren → weer intent. |
| Gebruiker | Wie het product gebruikt. Niet klant: dat is de business. |
| Senang | Op je gemak, tevreden. Nu en later. |
| Perspectief | Een blik op de cirkel. Een policy hoort bij één of meer perspectieven: labels, geen hiërarchie. In het bestand `perspectives`. |
| Principle | Eén richtinggevende uitspraak: het waarom achter de policies. Hij blijft gelden, ook als de techniek verandert. Niet standaard (keurslijf), niet afspraak (vrijblijvend). Vervangt kader. In de code `Principle`. |
| Comply or explain | Je volgt de policy, of je legt uit waarom niet. Een explain kan ook bij een punt van de basis dat nog niet juist of volledig is. |
| Policy | De concrete invulling van één of meer principles in een FCD-‹naam›, met de keuze erin. Passeren mag met comply or explain, tenzij de FCD-‹naam› de policy hard maakt: dan is geen explain mogelijk. Een quality gate toetst ertegen. In de code `Policy`. |
| Guardrail | Verzamelwoord voor de grenzen in de policies. Geen object. |
| Stap | Eén stap in de cirkel: het hoe. Uitgevoerd door de pipeline, zoals bouwen of deployen, of door een mens, zoals samen de policies doorlopen. Toetst nul of één policy. In de code `Step`. |
| Quality gate | Een moment waarop iets wel of niet door mag. Toetst één of meer policies. In de code `QualityGate`. |
| Keuze | Een besluit binnen een policy, zoals PostgreSQL of Playwright. In de code `Decision`. |
| Explain | Legt uit waarom een policy niet gevolgd wordt: een los object dat naar precies één policy verwijst. Twee soorten: niet van toepassing en afwijking. Een mens keurt hem goed: de eigenaar. In de code `Explanation`. |
| Basis | De basis is FCD-basis: alle stamgegevens, zoals perspectieven, principles, policies, stappen en quality gates. Onderhouden in FCD-studio (komt) door sim007, de eigenaar. Een FCD-‹naam› begint ermee. |
| FCD-basis | De showcase met de hele basis, dus alle policies. Eigenaar: sim007. Woont in FCD-studio (komt). |
| Eigenaar van FCD-‹naam› | De mens die eigenaar is van een FCD-‹naam›. Maakt die eerst samen met sim007 en onderhoudt hem daarna zelf. |
| FCD-model | Eén taal voor mens en machine: de objecten van FCD en hoe ze samenhangen. Het startpunt voor elke FCD-‹naam›. Niet CD-model. |
| Jouw FCD model | Jouw invulling van het FCD-model: principles met policies, keuzes en explains. Waar je staat, waar je heen wilt, welk perspectief aandacht nodig heeft. |
| FCD-‹naam› | Eén ingevulde FCD met een eigen naam, zoals FCD-startup. In de lopende tekst heet hij jouw FCD. Jouw FCD showcase is het product. Begint met de basis, die een voorbeeld is, en legt in een eigen YAML per policy comply or explain vast, en welke policies hard zijn. Voorbeelden: FCD-startup, FCD-classic en FCD-ideal. De repo heet fcd-‹naam›. |
| Declaratief bestand | Jouw FCD model vastgelegd: wat en waarom, reproduceerbaar. Het levert de platen, niet andersom. |
| FCD-taal | Eén taal voor mens en machine: de woorden en regels van het FCD-model (intent, subproduct, principle, quality gate), met de woorden die de markt al kent. Het declaratieve bestand (`*.fcd.yaml`, `apiVersion: fcd/v0`) is de FCD-taal voor de machine. |
| Continuous delivery | Een perspectief binnen FCD: er is altijd een werkende weg naar productie. |
| Backlog | Wat het FCD-model vraagt en nog niet is ingevuld. Niet "gaten". |
| FCD-criteria | Betrouwbaar, veilig, volledig, effectief, efficiënt en budget. Voor het product én voor FCD. |

## Van intent tot product

| Term | Betekenis |
|---|---|
| Intent | Wat de gebruiker wil, vanuit de persona: persona en userstory, waarom (objective), meten (key result), de stappen van de gebruiker. Intent is intent, geen norm. |
| Persona | De gebruiker van het product. |
| Product | Subproducten vormen samen een product. Het draait op productie. |
| Subproduct | De eenheid van deployment en van release. Bestaat uit één of meer containers, elk met een eigen lifecycle. Een squad is eigenaar van de implementatie. Nederlands en Engels hetzelfde. |
| Container | Hierin draait een service. Gebouwd uit code en libraries. |
| Bouwen, deployen, releasen | De stappen die maken. Bouwen levert een container, deployen zet een subproduct op een omgeving, releasen maakt een versie van een subproduct beschikbaar voor de gebruiker. |
| Squad | Klein en autonoom in het hoe, eigenaar van de implementatie van een (sub)product. Heeft een eigen naam, niet die van het product: eigenaarschap kan verhuizen. Samenstelling: mensen, mensen en AI-agents, of alleen AI-agents. |
| Productsquad | Een squad die eigenaar is van de implementatie van een (sub)product, voor de gebruikers. |
| FCD-squad | Een squad die eigenaar is van de implementatie van de FCD-subproducten (platform, FCD-pipeline, FCD-dashboard, Ops en SRE), voor de andere squads. |
| Tribe | Een groep squads rond de persona's van een (sub)domein. Kan eigenaar zijn van de implementatie. |
| Contract | De afspraak tussen subproducten. Contract first; het schema is onderdeel van het contract. |
| Registry | Waar elke container met zijn eigen versie staat. |
| Output | De software. |
| Outcome | Wat het voor de gebruiker oplevert. |

## Eigenaarschap en toetsen

| Term | Betekenis |
|---|---|
| Context | Geen object, maar de invulling van het geheel: wat ben je en wat wil je, langs People, Process en Product. |
| Label | People, Process of Product. Een object heeft één of meer labels: geen hiërarchie. |
| People, Process, Product | Geldt op elk niveau. Het product van het ene niveau draagt het process van het volgende, tot aan het werkproces van de gebruiker. |
| Werkproces | Het process van de gebruiker. Eigenaar: de gebruiker zelf of de business van de gebruiker. |
| FCD-subproducten | De subproducten van het product FCD: FCD-studio (komt), FCD-pipeline en FCD-dashboard. Squads werken ermee. Draaiende FCD. |
| FCD-studio | Komt. Het subproduct van FCD waarmee sim007 FCD-basis onderhoudt, en waarmee een eigenaar zijn FCD-‹naam› maakt en onderhoudt. Maakt ook de platen. Vervangt FCD-policy, de voorganger. |
| FCD-pipeline, fcd-pipeline, pipeline | Het product, de repo, het begrip. Zo ook FCD-dashboard, fcd-dashboard, dashboard. |
| Eigenaar van | Niet "maken met": wie iets maakt, blijft verantwoordelijk. Een mens is eigenaar en kan de implementatie delegeren aan een squad. |
| Verifiëren | Werkt het product goed? Gemeten met service level objectives, voor de producten en de FCD-subproducten. Continu. |
| Valideren | Is product gelijk aan intent? Gemeten met de objective en de key results. Continu. |
| Momentopname | De status op een gekozen moment, gegenereerd uit de data. Voor de historie en trendanalyse. |

## Showcases

| Term | Betekenis |
|---|---|
| Showcase | Laat werkend zien hoe het kan. Het opent het gesprek. |
| ShowKitchen | Het product in de showcases: software as a service voor restaurants. |
| FCD-basis, FCD-startup, FCD-classic, FCD-ideal, FCD-demo | De vijf showcases: hetzelfde product, ShowKitchen, op verschillende manieren van werken. FCD-basis heeft alle policies en woont in FCD-studio (komt). De andere hebben een eigen repository fcd-X; het product staat in sk-*, zoals sk-bestellen. FCD-demo is het bottom-up experiment: bevroren, en het houdt zijn oude platen. |

## Platen

Zes platen vormen de route, één is naslag. Zie [Platen](platen.md).

| Plaat | Betekenis |
|---|---|
| Praatplaat FCD | Waarom FCD? Het verhaal, voor het gesprek. Met de hand gemaakt. |
| Productplaat ShowKitchen | Waarvoor doe je het? Wat de gebruiker krijgt. Hoort bij het product. |
| Overzichtsplaat FCD-basis | Komt. Wat kan er allemaal? De hele basis, volledig. Een voorbeeld: de plaat van de basis bij [het FCD-model](model.md). |
| Stappenplaat naar FCD-‹naam› | Komt. Hoe kom ik er? De route voor de eigenaar, ook voor sim007. |
| Overzichtsplaat FCD-‹naam› | Komt. Wat kies ik? De keuzes van de eigenaar. Dezelfde soort plaat als de Overzichtsplaat FCD-basis. Voor FCD-demo was dat de Full Circle Delivery-plaat. |
| Checkplaat FCD-‹naam› | Komt. Klopt het en is het compleet? Plaat of status volgt uit de intent van FCD-studio. |
| Productplaat FCD | Komt. Naslag: wat zit waar? Eén product FCD, met de subproducten, de repo's en de flow. |

Alle platen behalve de Praatplaat FCD worden gegenereerd uit een declaratief bestand. De Productplaat ShowKitchen maakt het product, de andere maakt FCD-studio (komt).
