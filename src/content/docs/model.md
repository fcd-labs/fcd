---
title: "Het FCD-model"
---

:::note[In ontwikkeling]
Inventaris, verre van compleet. Grow through doing.
:::

Het FCD-model is één taal voor mens en machine: de objecten van FCD en hoe ze samenhangen, met de woorden die de markt al kent. Het is het startpunt voor jouw FCD.

Bij elk object staan de marktterm en de naam in de code (Engels). De volledige lijst staat [onderaan](#de-objecten).

## Context

Context is geen object, maar de invulling van het geheel: wat ben je en wat wil je. Je kijkt langs drie assen: People, Process en Product. Elk object heeft één of meer van deze labels: labels, geen hiërarchie, net als de perspectieven bij een policy.

| As | Voorbeelden |
|---|---|
| People | startup, mkb, enterprise; tribe, squads, teams |
| Process | geen proces, waterval, agile, scrum, CI/CD |
| Product | architectuur, platform, containers, requirements |

Je antwoorden staan als eigenschappen van jouw FCD in het declaratieve bestand. Hoe je ze samen invult, staat bij [jouw FCD model](jouw-fcd-model.md).

People, Process, Product geldt op elk niveau. Het product van het ene niveau draagt het process van het volgende, tot aan het werkproces van de gebruiker. Daar doe je het voor: de gebruiker staat in het midden van de [praatplaat](verhaal-presentatie.md).

| Niveau | People | Process | Product (eigenaar van) |
|---|---|---|---|
| Gebruiker | De gebruiker | Werkproces | Gebruikt het product |
| Productsquads | Mensen en AI-agents | FCD | Het product, draaiend |
| FCD-squad | Mensen en AI-agents: platform, CI/CD, observability, SRE en Ops | FCD | De FCD-producten, draaiend |

- **Twee soorten product:** de FCD-producten (zoals FCD-pipeline en FCD-dashboard) en het product voor de gebruiker.
- **Process is meer dan FCD:** het werkproces van de gebruiker hoort er ook bij.

## Eigenaarschap

- **Eigenaar van, niet maken met.** Wie iets maakt, blijft verantwoordelijk.
- **Een mens is eigenaar.** Die kan de implementatie delegeren aan een squad; die heeft autonomie in het hoe, binnen de policies. In fcd-labs is sim007 eigenaar, de FCD-squad doet de implementatie.
- **Eigenaar van het werkproces:** de gebruiker zelf, of de business van de gebruiker. Dat hangt af van de context.

## Policies

De basis is de policy: toetsbaar, in een stap, bij een gate of door een mens. Een policy hoort bij minimaal één principle (het waarom) en bij minimaal één perspectief (de view).

1. De policy is de kern. Principle en perspectief zijn eigenschappen van de policy. Labels, geen hiërarchie: er wordt niets overgenomen.
2. Een policy hangt ook aan een plek. End-to-end testen op Test en op Acceptatie zijn twee policies. De omgeving in de policy is optioneel: elke FCD kiest of hij die gebruikt.
3. Comply or explain doe je op een policy: een explain legt uit waarom een policy niet gevolgd wordt. Er zijn twee soorten: niet van toepassing en afwijking. Ook een punt van de basis dat nog niet juist of volledig is, kan een explain krijgen; de explain gaat dan mee in de output.

Een policy heeft één grens: passeren mag met comply or explain. Jouw FCD kan een policy hard maken: daar is geen explain mogelijk. Dat staat in de eigen YAML; de basis is een voorbeeld. Ook een ongeplande spoedrelease gaat door de pipeline.

## Principles

Eén principle is één uitspraak: het waarom achter de policies. Het principle zegt wat en waarom, voor elke FCD. De policy is de concrete invulling in jouw FCD, met de keuze erin.

1. Een policy vult één of meer principles in. Dezelfde invulling bij twee principles is één policy met twee principles (`principles`, een lijst).
2. Elk principle heeft minstens één policy. Volg je een principle niet, zoals Kubernetes, dan heeft het een policy met een explain.

Comply or explain doe je op de policies die het principle invullen. De grenzen staan in de policies; samen zijn dat de guardrails voor AI. De principles van de basis staan bij [de basis als voorbeeld](#de-basis-als-voorbeeld).

## Perspectieven

Een perspectief is een blik op de cirkel, zoals domein, testen of security. Een policy hoort bij één of meer perspectieven (`perspectives`, een lijst): labels, geen hiërarchie. Agile/DevOps en AI kunnen bij elke policy horen. Alle perspectieven van de praatplaat tellen mee, ook het lege vak: welk perspectief mist bij jou?

## Stappen en quality gates

Een policy zegt wat moet gelden. Een stap zegt hoe het gebeurt. Een stap wordt uitgevoerd door de pipeline of door een mens, en toetst nul of één policy. Er zijn twee soorten stappen:

- **Stappen die maken.** Ze brengen het product verder en toetsen geen policy.
  - **Bouwen:** code en open source libraries worden één container.
  - **Deployen:** per subproduct. Eén deployment zet één versie van één subproduct op één omgeving.
  - **Releasen:** per subproduct. Eén versie van een subproduct komt beschikbaar voor de gebruiker.
- **Stappen die toetsen.** Elke stap toetst één policy, zoals unittests tegen Unittesten.

Een quality gate is een moment waarop iets wel of niet door mag. Hij toetst tegen één of meer policies; een policy kan bij meer gates horen. Een policy kan ook zonder stap bestaan, zoals Database: PostgreSQL.

Containers hebben binnen het subproduct een eigen lifecycle. Container, subproduct en product hebben elk een eigen versie, in semantic versioning. Een repository gaat nooit over de grens van een subproduct heen.

## De basis als voorbeeld

:::note[Volgt]
Hier komt de plaat van de basis, gegenereerd uit `fcd.fcd.yaml` in FCD-policy: de perspectieven, principles, policies, quality gates en stappen in één beeld.
:::

De basis is een voorbeeld, onderhouden in [FCD-policy](https://github.com/fcd-labs/fcd-policy). Jouw FCD begint ermee en kiest per policy comply or explain.

## FCD-criteria

Zes criteria. Ze gelden voor het product én voor FCD zelf.

| FCD-criterium | Engels | ISO/IEC 25010:2023 |
|---|---|---|
| Betrouwbaar | Reliable | Functional suitability (juistheid), compatibility, reliability, flexibility (schaalbaarheid) |
| Veilig | Secure and safe | Security, safety |
| Volledig | Complete | Functional suitability (volledigheid) |
| Effectief | Effective | Functional suitability (geschiktheid), interaction capability, maintainability (testbaarheid) |
| Efficiënt | Efficient | Performance efficiency |
| Budget | Budget | geen: zonder geld geen product en geen FCD |

Wijzigbaar is geen FCD-criterium. Het product wordt opnieuw gemaakt uit de intent; wat dat overleeft (interfaces, contracten en data) valt onder betrouwbaar en volledig.

## Verifiëren en valideren

"Test" draagt twee betekenissen. FCD leent de bekende termen.

| | Toetst | Meet je met | Geldt voor |
|---|---|---|---|
| Verifiëren | Werkt het product goed? | Service level objectives | De producten en de FCD-producten |
| Valideren | Is product gelijk aan intent? | Objective en key results | De intent |

Beide gebeuren continu, niet op twee momenten. Het bewijs ontstaat bij elke stap: continuous compliance in plaats van een audit achteraf.

Voor de mens is er een momentopname op een gekozen moment, voor de historie en trendanalyse. De data levert de momentopname, niet andersom.

## Entity-relationship-model

Alles in één beeld, als samenvatting van deze pagina. Eerst de bevestigde relaties.

```mermaid
erDiagram
    DOMEIN ||--|{ PERSONA : "heeft"
    SQUAD ||--|{ TEAM : "bestaat uit"
    SQUAD }|--|| DOMEIN : "werkt voor"
    AFWIJKING }o--|| POLICY : "legt uit"
    SQUAD ||--|{ SUBPRODUCT : "is eigenaar van"
    PRODUCT ||--|{ SUBPRODUCT : "bestaat uit"
    SUBPRODUCT ||--|{ CONTAINER : "bestaat uit"
    SERVICE }|--|| CONTAINER : "draait in"
    SQUAD ||--o{ MENS : "heeft als lid"
    SQUAD ||--o{ AI_AGENT : "heeft als lid"
    MENS ||--o{ AFWIJKING : "keurt goed"
    SUBPRODUCT ||--|{ REPOSITORY : "heeft"
    REPOSITORY ||--|{ SERVICE : "bevat de code van"
    DEPLOYMENT }o--|| SUBPRODUCT : "zet een versie van"
    DEPLOYMENT }o--|| OMGEVING : "op"
    RELEASE }o--|| SUBPRODUCT : "is een release van"
    CONTRACT }o--|{ SUBPRODUCT : "is een afspraak tussen"
    REGISTRY ||--o{ CONTAINER : "bewaart elke versie van"
```

Modelkeuzes: één of meer persona's per domein, en één monorepo per subproduct of één repository per service.

### Policies, principles en perspectieven

Concept: deze relaties zijn nog te bevestigen.

```mermaid
erDiagram
    POLICY }|--|{ PERSPECTIEF : "hoort bij"
    PRINCIPLE }o--o{ PRINCIPLE : "is onderdeel van"
    POLICY }|--|{ PRINCIPLE : "vult in"
    POLICY ||--o{ KEUZE : "bevat"
    POLICY }o--o| OMGEVING : "geldt op"
    POLICY }o--o| SUBPRODUCT : "geldt voor"
    POLICY }o--o| WAY_OF_WORKING : "geldt voor"
    STAP }o--o| POLICY : "toetst"
    QUALITY_GATE }o--|{ POLICY : "toetst"
    STAP }o--o| QUALITY_GATE : "hoort bij"
    QUALITY_GATE }o--o{ STAP : "staat vóór"
    PIPELINE ||--|{ STAP : "bevat, in volgorde"
    AFWIJKING }o--|| POLICY : "legt uit"
```

## De objecten

Status *bevestigd*: beschrijving bevestigd. Status *concept*: beschrijving nog te bevestigen. Status *opgenomen*: als object opgenomen, beschrijving nog te bevestigen. Onder elk object staat de naam in de code (Engels). De labels People, Process en Product staan bij [Context](#context).

| Object | Marktterm | Beschrijving | Status | Labels |
|---|---|---|---|---|
| Persona<br/>`Persona` | Person (C4) | De gebruiker van het product. Die moet senang zijn. | bevestigd | People |
| Domein<br/>`Domain` | Domain (Backstage) | Het domein van de persona. | bevestigd | People, Product |
| Organisatie<br/>`Organization` | Group (Backstage) | De organisatie, zoals tribe en squad. | bevestigd | People |
| Tribe<br/>`Group` (type: tribe) | Groep teams, tribe (Spotify-model) | Een groep squads rond de persona's van een (sub)domein. Kan eigenaar zijn. | bevestigd | People |
| Squad<br/>`Group` (type: squad, `kind`, `composition`) | Team (Team Topologies), squad (Spotify-model) | Klein en autonoom in het hoe. Bestaat uit teams die werken aan maatwerksoftware van één domein. Is eigenaar (`owner`) van een (sub)product. Heeft een eigen naam, niet die van het product: eigenaarschap kan verhuizen. Soort (`kind`): productsquad, eigenaar van een (sub)product voor de gebruikers; of FCD-squad, eigenaar van de FCD-producten voor de andere squads. Samenstelling: mensen, mensen en AI-agents, of alleen AI-agents. | bevestigd | People |
| Mens<br/>`Human` | User (Backstage), Person | Een mens in de organisatie, zoals een product owner of ontwikkelaar. Kan eigenaar zijn en goedkeuren. Lid van een squad. | bevestigd | People |
| AI-agent<br/>`AIAgent` | geen vaste term; eigen object | Een AI-agent die werk doet in een squad, zoals bouwen, testen of reviewen. Kan geen eigenaar zijn en niet goedkeuren. | bevestigd | People |
| Principle<br/>`Principle` | Principle (Corporate Governance Code, ArchiMate, TOGAF) | Eén richtinggevende uitspraak, met wat en waarom, voor elke FCD. Eigenschap van de policy. Kan onderdeel zijn van andere principles. Heeft minstens één policy; geen eigen explain. | bevestigd | People, Process, Product |
| Policy<br/>`Policy` | Policy (policy as code); common control (control mapping) | De kern: de concrete invulling van één of meer principles (`principles`) in een FCD-‹naam›, met de keuze erin. Hoort bij één of meer perspectieven (`perspectives`). Optioneel met de omgeving waar hij geldt. Passeren mag met comply or explain, tenzij de FCD-‹naam› de policy hard maakt. Een quality gate toetst ertegen. | concept | People, Process, Product |
| Afwijking<br/>`Explanation` | PolicyException (Kyverno) | De explain bij een policy. Een los object dat naar precies één policy verwijst; de views tonen hem onder die policy. Twee soorten: niet van toepassing (de policy past niet) en afwijking (de policy past wel, maar wordt bewust niet gevolgd). Met reden, goedkeurder en einddatum, ook bij niet van toepassing. De goedkeurder is altijd een mens: de eigenaar. | bevestigd | People, Process |
| Team<br/>`Group` (type: team) | Group, soort team (Backstage) | Wie het werk doet. Soorten zijn mogelijk. | concept | People |
| Product<br/>`Product` | System | Subproducten vormen samen een product. Eigen versie (semantic versioning). | bevestigd | Product |
| Subproduct<br/>`SubProduct` | System | De eenheid van deployment en van release. Bestaat uit één of meer containers. Een squad is eigenaar. Eigen versie (semantic versioning). Heeft één of meer repositories. | bevestigd | Product |
| Stap<br/>`Step` | Step, stage (CI/CD); TaskRun binnen PipelineRun (CDEvents) | Een stap in de cirkel: het hoe. Uitgevoerd door de pipeline of door een mens. Toetst nul of één policy (`policy`). | concept | Process |
| Omgeving<br/>`Environment` | Environment (CDEvents) | Waar een subproduct terechtkomt. | concept | Product |
| Quality gate<br/>`QualityGate` | geen; eigen term | Een moment waarop iets wel of niet door mag. Toetst tegen één of meer policies (`policies`). | concept | Process |
| Perspectief<br/>`Perspective` | Viewpoint (ISO/IEC/IEEE 42010) | Een manier van kijken, zoals domein, testen of security. Eigenschap van de policy: in het bestand een lijst bij de policy (`perspectives`), labels, geen hiërarchie. Alle perspectieven van de praatplaat, ook het lege vak. | concept | People, Process, Product |
| Keuze<br/>`Decision` | Architecture Decision Record (ADR) | Een besluit binnen een policy, zoals PostgreSQL of Playwright. Een policy heeft nul of meer keuzes. | concept | Process, Product |
| Way of working<br/>`WayOfWorking` | Way of Working (OMG Essence) | Hoe jouw FCD werkt: de pipeline, de policies en de afwijkingen. FCD-demo is een way of working. | concept | People, Process |
| Dashboard<br/>`Dashboard` | geen; eigen term | Maakt zichtbaar hoe het gaat. | concept | Process, Product |
| Repository<br/>`Repository` | Source (SLSA) | Waar de code staat van één of meer services van één subproduct. Gaat nooit over de grens van een subproduct heen. | bevestigd | Product |
| Open source software (OSS)<br/>`OpenSourceComponent` | Component (CycloneDX) | Open source componenten die worden gebruikt. Ook eigen code kan open source zijn. | concept | Product |
| Library<br/>`Library` | Component, soort library (CycloneDX) | Een bibliotheek die een subproduct gebruikt. Kan open source zijn. | concept | Product |
| Container<br/>`Container` | Container; de facto standaard | Hierin draait een service. Eigen versie (semantic versioning). Wordt gebouwd uit code en libraries. | bevestigd | Product |
| Service<br/>`Service` | Service (CDEvents) | Draait in een container. | bevestigd | Product |
| Kubernetes-cluster<br/>`KubernetesCluster` | Kubernetes cluster; de facto standaard | Waar containers draaien. | concept | Product |
| Testsoort<br/>`TestType` | geen; eigen term | Een soort test, zoals unit of contract. | concept | Process |
| Architectuurstijl<br/>`ArchitectureStyle` | geen; eigen term | Zoals monoliet of microservices. | concept | Product |
| Objective<br/>`Objective` | Objective (OKR) | Het doel bij de intent. Valideren: is product gelijk aan intent? | concept | People, Product |
| Contract<br/>`Contract` | API contract (OpenAPI, Pact) | De afspraak over de API tussen twee subproducten. Wordt aan beide kanten getest. Contract first. | concept | Process, Product |
| Registry<br/>`Registry` | Container registry (OCI) | Waar elke container met zijn eigen versie staat. Bij deployen komt de container hier vandaan. | concept | Product |
| Keten<br/>`ValueStream` | Value stream (IT4IT) | De keten waarin waarde naar de persona stroomt. | opgenomen | People, Process |
| Soort werk<br/>`WorkItemType` | Flow item (Flow Framework) | Zoals feature, defect, risk of debt. | opgenomen | Process |
| Key result<br/>`KeyResult` | Key result (OKR) | Het meetbare resultaat bij een objective. | opgenomen | People, Product |
| Release<br/>`Release` | Release (ITIL) | Een release van een subproduct: gepland of ongepland (spoed). Hoe een release is samengesteld, is een modelkeuze. | opgenomen | Process |
| Deployment<br/>`Deployment` | Deployment (Port, OpenTelemetry) | Eén deployment zet één versie van één subproduct op één omgeving. | bevestigd | Process |
| Service level objective<br/>`ServiceLevelObjective` | SLO (OpenSLO) | De afgesproken kwaliteit van een service, bij het product en bij de FCD-producten. Verifiëren: werkt het product goed? | opgenomen | Process, Product |
| Kwetsbaarheid<br/>`Vulnerability` | Vulnerability (CycloneDX) | Een bekende kwetsbaarheid in een component. | opgenomen | Product |
| Licentie<br/>`License` | License (CycloneDX) | De licentie van open source software of een library. | opgenomen | Product |
| Incident<br/>`Incident` | Incident (ITIL) | Een verstoring voor de persona. | opgenomen | Process, Product |
| Change<br/>`Change` | Change (ITIL) | Een wijziging in productie. | opgenomen | Process |
| Rol<br/>`Role` | Business role (ArchiMate) | Zoals product owner of platform engineer. Kan aan een mens of een AI-agent hangen. | opgenomen | People |
| Doelgroep<br/>`TargetGroup` | geen; eigen term | Een groep persona's. | opgenomen | People |
| Fabriek<br/>`Factory` | geen; eigen term | De standaard die de FCD-squad levert, zoals de golden pipeline. | opgenomen | Process, Product |
| Branchingstrategie<br/>`BranchingStrategy` | geen; eigen term | Zoals trunk-based of GitFlow. | opgenomen | Process |
| Gebeurtenis<br/>`Event` | Event (CDEvents) | Zoals een gestarte pipeline of een nieuwe kwetsbaarheid. | opgenomen | Process |
| Artefact<br/>`Artifact` | Artifact (SLSA, CDEvents) | Wat de pipeline bouwt, zoals een container-image. | opgenomen | Product |
| Pipeline<br/>`Pipeline` | Pipeline, PipelineRun (CDEvents) | Een groep stappen in een vaste volgorde, zoals de golden pipeline. | opgenomen | Process |
| Backlog<br/>`Backlog` | Product backlog (Scrum, IT4IT) | Waar de intent landt voordat het werk wordt. | opgenomen | Process |

