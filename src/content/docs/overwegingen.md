---
title: "Overwegingen"
---

:::note[In ontwikkeling]
Denkwerk, net als het model nooit af. Wat vaststaat, staat bij [het FCD-model](model.md).
:::

Hier staan overwegingen achter FCD. Per overweging: de vraag, mijn overweging en wat het betekent voor FCD.

## FCD ook zonder AI

*28 november 2026*

**Vraag:** werkt FCD ook zonder AI?

**Overweging:** ja. De gebruiker die senang is, de cirkel, principles met comply or explain en eigenaarschap bestonden al vóór AI. Maar zonder AI had ik FCD-demo niet kunnen maken. En zonder 40+ jaar ervaring had AI het niet goed gemaakt: AI gaf de snelheid, ervaring de richting. AI versterkt wat er is, het goede en het slechte.

**Voor FCD:** de principles zijn ervaring, zo vastgelegd dat AI ermee kan werken.

## Principles, balans en context

*28 november 2026*

**Vraag:** remmen principles je af?

**Overweging:** ik wil snel resultaat. Principles zonder explain worden een keurslijf, explain zonder principles wordt chaos. Comply or explain houdt snelheid en principles in balans. En principles moeten rekening houden met context: people, process en product.

**Voor FCD:** het principle zegt wat en waarom, voor iedereen. De policy vult het in voor jouw context. De explain is bewust afwijken, zichtbaar, met een reden, een mens die goedkeurt en een einddatum.

## People, process, product: de keten

*28 november 2026*

**Vraag:** wat is process, en van wie is het?

**Overweging:** people, process, product geldt op elk niveau. De gebruiker heeft een werkproces en gebruikt daarvoor draaiende software. De squads zijn eigenaar van draaiende software, gemaakt met FCD. Het team dat platform, CI/CD, observability, SRE en Ops levert, is eigenaar van draaiende FCD. Niet "maken met", maar "eigenaar van". Process is meer dan FCD.

**Voor FCD:** het product van het ene niveau draagt het process van het volgende, tot aan het werkproces van de gebruiker. Daar doe je het voor. Zie [het FCD-model](model.md#context).

## Het platform: in de tribe

*28 november 2026*

**Vraag:** hoort het team voor de FCD-subproducten in de tribe, of bij de hele enterprise?

**Overweging:** in de tribe. Mijn ideale organisatie is een tribe voor een aantal persona's van een (sub)domein, met squads die autonomie hebben in het hoe, en een FCD-squad die platform, CI/CD, observability, SRE en Ops levert. Een platformteam voor de hele enterprise werkt volgens mij niet effectief en efficiënt. Of dat in het AI-tijdperk blijft gelden, weet ik nog niet. Geen enabling team: dat helpt tijdelijk, de FCD-squad blijft eigenaar.

**Voor FCD:** een mens is eigenaar en kan de implementatie delegeren. In een tribe gaat de implementatie van de FCD-subproducten naar de FCD-squad, en die van het product naar de productsquads. Zie [het FCD-model](model.md#eigenaarschap).

## Standaard of maatwerk

*28 november 2026*

**Vraag:** kopen of bouwen, nu AI software kan genereren?

**Overweging:** wat je onderscheidt (je kerndomein) is maatwerk. Wat iedereen nodig heeft (commodity) neem je af als product. Daartussen beslist de context. AI maakt maatwerk goedkoop, maar niet het bezitten ervan. Generate is voor mij gewoon build. 4GL, 5GL en low code beloofden ook sneller code, en liepen vast op wat geen generator oplost: de intent, het eigenaarschap en de levenscyclus.

**Voor FCD:** wat je ook kiest, iemand is eigenaar en de cirkel gaat rond.

## De intent is de bron

*28 november 2026*

**Vraag:** wat is de bron: de intent of de code?

**Overweging:** de intent, en niks anders. Code is een waardevolle tussenstap: één vastgelegde vertaling van de intent, die je kunt lezen, testen, scannen, versioneren en terugdraaien.

**Voor FCD:** de intent is de bron, code is een tussenstap, het product voor de gebruiker is het doel.

## Variatie bij het maken, betrouwbaarheid bij de gebruiker

*28 november 2026*

**Vraag:** moet AI deterministisch zijn?

**Overweging:** niet bij het maken. Mensen zijn ook niet deterministisch, en de mens kan niet eens een volledige en betrouwbare intent maken. Dezelfde intent leidt niet tot exact hetzelfde resultaat, en dat is prima. Betrouwbaarheid hoort bij de gebruiker: de gast verwacht dat elke bestelling aankomt.

**Voor FCD:** wat draait, is precies wat getoetst is (build once, deploy many). Onvolledige intent en variatie bij het maken zijn de reden voor de cirkel: toetsen, meten, leren, de intent bijwerken.

## Eén taal voor mens, AI en machine

*28 november 2026*

**Vraag:** waarom hebben we nog programmeertalen?

**Overweging:** in de toekomst zie ik één taal die mens, AI en machine kunnen lezen. Geen .NET, Java of TypeScript. AI vertaalt en legt uit, dus de taal hoeft niet makkelijk te zijn voor mensen, wel precies. De intent beschrijft het wat en waarom. De taal beschrijft het wat en hoe.

**Voor FCD:** het wat in de intent en het wat in de taal moeten kloppen. Daar zitten het contract en de toets.

## Verifiëren en valideren, continu

*28 november 2026*

**Vraag:** wat toetst een test eigenlijk?

**Overweging:** "test" draagt twee betekenissen. Ik leen de bekende termen. Verifiëren: werkt het product goed? Dat meet je met service level objectives, voor de producten én de FCD-subproducten. Valideren: is product gelijk aan intent? Dat meet je met de objective en de key results. Beide continu, niet op twee momenten.

**Voor FCD:** zie [het FCD-model](model.md#verifiëren-en-valideren).

## Historie in plaats van een statusrapport

*28 november 2026*

**Vraag:** heb je in continuous compliance nog een rapport of een audit nodig?

**Overweging:** de audit als moment achteraf past niet bij continuous compliance: het bewijs ontstaat bij elke stap. Het statusrapport als stuurmiddel is een legacy-functie. Wie wil weten hoe het gaat, kijkt live. Een momentopname op een gekozen moment blijft waardevol, voor de historie en trendanalyse.

**Voor FCD:** de data levert de momentopname, niet andersom. Niemand schrijft hem, en hij kan niet afwijken van wat er echt gebeurde.
