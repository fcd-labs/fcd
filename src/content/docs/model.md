---
title: "Het FCD-model"
---

:::note[In ontwikkeling]
Inventaris, verre van compleet. Grow through doing.
:::

Het FCD-model is één taal: de bouwstenen van jouw FCD, beschreven en per perspectief geplaatst. Business, IT en teams praten over hetzelfde.

Woorden lenen waar de markt ze heeft, alleen toevoegen wat de markt mist. Daarom staat bij elk object de marktterm. De Nederlandse naam staat op de [praatplaat](verhaal-presentatie.md); de code is Engels. De volledige lijst objecten staat [onderaan](#de-objecten).

## People, process, product

People, process, product geldt op elk niveau. Het product van het ene niveau draagt het process van het volgende, tot aan het werkproces van de gebruiker. Daar doe je het voor.

| Niveau | People | Process | Product (eigenaar van) |
|---|---|---|---|
| Gebruiker | De gebruiker | Werkproces | Gebruikt draaiende software |
| Squads | Squads | FCD | Draaiende software |
| FCD-producten | Het team voor platform, CI/CD, observability, SRE en Ops | FCD | Draaiende FCD |

- **Eigenaar van, niet maken met.** Wie iets maakt, blijft verantwoordelijk.
- **Eigenaar van het werkproces:** de gebruiker zelf, of de business van de gebruiker. Dat hangt af van de context.
- **Eigenaar van FCD:** de tribe. De squads hebben autonomie in het hoe, binnen de kaders.
- **Twee soorten product:** de FCD-producten (zoals de pipeline en het dashboard) en het product voor de gebruiker. Daar doe je het voor.
- **Process is meer dan FCD:** het werkproces van de gebruiker hoort er ook bij.

## Van code tot product

Vijf bouwstenen: code, OSS libs, container, deelproduct, product. Drie werkwoorden:

- **Bouwen:** code en OSS libs worden één container.
- **Deployen:** per deelproduct. Eén deployment zet één versie van één deelproduct op één omgeving.
- **Releasen:** per deelproduct. Eén versie van een deelproduct komt beschikbaar voor de gebruiker.

Containers hebben binnen het deelproduct een eigen lifecycle.

Container, deelproduct en product hebben elk een eigen versie, in semantic versioning. Een repository gaat nooit over de grens van een deelproduct heen.

## Kaders

Eén kader is één uitspraak. Bij elk kader geldt comply or explain. Samen zijn de kaders de guardrails voor AI.

| Kader | Explain toegestaan |
|---|---|
| Containerization | ja |
| Kubernetes | ja |
| Automate everything | ja |
| Single source of truth | ja |
| Everything as code | ja |
| Declarative | ja |
| GitOps (declarative, single source of truth, automatisch uitrollen) | ja |
| CI/CD – the only way to production | nee |
| Contract first: tussen deelproducten | nog te bepalen |
| Datamodel first: binnen een deelproduct | nog te bepalen |

Ook een ongeplande spoedrelease gaat door de pipeline. Daarom geen explain bij "the only way to production".

## Entity-relationship-model

Alleen bevestigde relaties.

```mermaid
erDiagram
    DOMEIN ||--|{ PERSONA : "heeft"
    SQUAD ||--|{ TEAM : "bestaat uit"
    SQUAD }|--|| DOMEIN : "werkt voor"
    AFWIJKING }o--|| KADER : "verwijst naar"
    SQUAD ||--|{ DEELPRODUCT : "is eigenaar van"
    PRODUCT ||--|{ DEELPRODUCT : "bestaat uit"
    DEELPRODUCT ||--|{ CONTAINER : "bestaat uit"
    SERVICE }|--|| CONTAINER : "draait in"
    SQUAD ||--o{ MENS : "heeft als lid"
    SQUAD ||--o{ AI_AGENT : "heeft als lid"
    MENS ||--o{ AFWIJKING : "keurt goed"
    DEELPRODUCT ||--|{ REPOSITORY : "heeft"
    REPOSITORY ||--|{ SERVICE : "bevat de code van"
    DEPLOYMENT }o--|| DEELPRODUCT : "zet een versie van"
    DEPLOYMENT }o--|| OMGEVING : "op"
    RELEASE }o--|| DEELPRODUCT : "is een release van"
```

Modelkeuzes: één of meer persona's per domein, en één monorepo per deelproduct of één repository per service.

### Kaders, perspectieven en policies

Concept: deze relaties zijn nog te bevestigen.

```mermaid
erDiagram
    KADER }|--|{ PERSPECTIEF : "hoort bij"
    KADER }o--o{ KADER : "is onderdeel van"
    POLICY }o--|| KADER : "vult in"
    POLICY ||--o{ KEUZE : "bevat"
    POLICY }o--o| OMGEVING : "geldt op"
    POLICY }o--o| DEELPRODUCT : "geldt voor"
    POLICY }o--o| WAY_OF_WORKING : "geldt voor"
    PIPELINE_ACTIE }o--o{ POLICY : "toetst"
    QUALITY_GATE }o--|{ POLICY : "toetst"
    AFWIJKING }o--o| POLICY : "legt uit"
    AFWIJKING }o--o| KADER : "legt uit"
```

Het kader zegt wat en waarom, voor elke FCD. De policy is de concrete invulling in jouw FCD-‹naam›, met de keuze erin.

1. Een kader hoort bij één of meer perspectieven. Een perspectief is een groepering, een label. Agile/DevOps en AI kunnen bij elk kader horen.
2. Een policy is de concrete invulling van één kader. Hoort dezelfde invulling bij twee kaders, dan zijn het twee policies.
3. Een policy hangt ook aan een plek. End-to-end testen op Test en op Acceptatie zijn twee policies. De omgeving in de policy is optioneel: elke FCD kiest of hij die gebruikt.
4. Elk kader heeft minstens één policy. Zo niet, dan staat er een explain op dat kader.
5. Comply or explain geldt voor alles: een afwijking legt uit waarom een policy of een kader niet gevolgd wordt.
6. Een quality gate toetst tegen één of meer policies. Een policy kan bij meer gates horen.

Een policy zegt wat moet gelden. Een stap (pipeline-actie) zegt hoe het gebeurt. Een stap toetst nul of meer policies: bouwen heeft er geen, security en versheid toetst er meer. Een policy kan ook zonder stap bestaan, zoals Database: PostgreSQL.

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
| Verifiëren | Werkt het product goed? | KPI's | De producten en de FCD-producten |
| Valideren | Is product gelijk aan intent? | Objective en key results | De intent |

Beide gebeuren continu, niet op twee momenten. Het bewijs ontstaat bij elke stap: continuous compliance in plaats van een audit achteraf.

Voor de mens is er een momentopname op een gekozen moment, voor de historie en trendanalyse. De data levert de momentopname, niet andersom.

## De objecten

Status *bevestigd*: beschrijving bevestigd. Status *concept*: beschrijving nog te bevestigen. Status *opgenomen*: als object opgenomen, beschrijving nog te bevestigen. Onder elk object staat de naam in de code (Engels).

| Object | Marktterm | Beschrijving | Status |
|---|---|---|---|
| Persona<br/>`Persona` | Person (C4) | De gebruiker van het product. Die moet senang zijn. | bevestigd |
| Domein<br/>`Domain` | Domain (Backstage) | Het domein van de persona. | bevestigd |
| Organisatie<br/>`Organization` | Group (Backstage) | De organisatie, zoals tribe en squad. | bevestigd |
| Tribe<br/>`Group` (type: tribe) | Group, soort tribe (Backstage) | Onderdeel van de organisatie. | bevestigd |
| Squad<br/>`Group` (type: squad, `composition`) | Group, soort squad (Backstage) | Bestaat uit teams die werken aan maatwerksoftware van één domein. Is eigenaar van deelproducten. Samenstelling: mensen, mensen en AI-agents, of alleen AI-agents. | bevestigd |
| Mens<br/>`Human` | User (Backstage), Person | Een mens in de organisatie, zoals een product owner of ontwikkelaar. Kan eigenaar zijn en goedkeuren. Lid van een squad. | bevestigd |
| AI-agent<br/>`AIAgent` | geen vaste term; eigen object | Een AI-agent die werk doet in een squad, zoals bouwen, testen of reviewen. Kan geen eigenaar zijn en niet goedkeuren. | bevestigd |
| Kader<br/>`Principle` | Principle (ArchiMate, TOGAF) | Eén richtinggevende uitspraak, met wat en waarom, voor elke FCD. Hoort bij één of meer perspectieven (`perspectives`), en kan onderdeel zijn van andere kaders. Heeft minstens één policy, anders een explain. Comply or explain. Eigenschap: explain toegestaan (ja of nee). | bevestigd |
| Policy<br/>`Policy` | Policy (policy as code) | De concrete invulling van één kader (`principle`) in jouw FCD-‹naam›, met de keuze erin. Optioneel met de omgeving waar hij geldt. Een quality gate toetst ertegen. | concept |
| Afwijking<br/>`Explanation` | PolicyException (Kyverno) | De explain bij een policy, of bij een kader zonder policy. Verwijst naar die policy of dat kader en naar het object dat afwijkt. Met reden, goedkeurder en einddatum. De goedkeurder is altijd een mens: de eigenaar. | bevestigd |
| Team<br/>`Group` (type: team) | Group, soort team (Backstage) | Wie het werk doet. Soorten zijn mogelijk, zoals een platformteam. | concept |
| Product<br/>`Product` | vergelijkbaar: System (Backstage) | Deelproducten vormen samen een product. Eigen versie (semantic versioning). | bevestigd |
| Deelproduct<br/>`SubProduct` | vergelijkbaar: Component (Backstage); bewust niet overgenomen | De eenheid van deployment en van release. Bestaat uit één of meer containers. Een squad is eigenaar. Eigen versie (semantic versioning). Heeft één of meer repositories. | bevestigd |
| Pipeline-actie<br/>`PipelineAction` | TaskRun binnen PipelineRun (CDEvents) | Een stap waarmee een deelproduct geleverd wordt: het hoe. Toetst nul of meer policies (`policies`). | concept |
| Omgeving<br/>`Environment` | Environment (CDEvents) | Waar een deelproduct terechtkomt. | concept |
| Quality gate<br/>`QualityGate` | geen; eigen term | Een moment waarop iets wel of niet door mag. Toetst tegen één of meer policies (`policies`). | concept |
| Perspectief<br/>`Perspective` | Viewpoint (ISO/IEC/IEEE 42010) | Een manier van kijken, zoals domein, testen of security. In het bestand een groepering van kaders, als label. Alle perspectieven van de praatplaat, ook het lege vak. | concept |
| Keuze<br/>`Decision` | Architecture Decision Record (ADR) | Een besluit binnen een policy, zoals PostgreSQL of Playwright. Een policy heeft nul of meer keuzes. | concept |
| Way of working<br/>`WayOfWorking` | Way of Working (OMG Essence) | Hoe jouw FCD werkt: de pipeline, de policies en de afwijkingen. FCD-demo is een way of working. | concept |
| Dashboard<br/>`Dashboard` | geen; eigen term | Maakt zichtbaar hoe het gaat. | concept |
| Repository<br/>`Repository` | Source (SLSA) | Waar de code staat van één of meer services van één deelproduct. Gaat nooit over de grens van een deelproduct heen. | bevestigd |
| Open source software (OSS)<br/>`OpenSourceComponent` | Component (CycloneDX) | Open source componenten die worden gebruikt. Ook eigen code kan open source zijn. | concept |
| Library<br/>`Library` | Component, soort library (CycloneDX) | Een bibliotheek die een deelproduct gebruikt. Kan open source zijn. | concept |
| Container<br/>`Container` | Container; de facto standaard | Hierin draait een service. Eigen versie (semantic versioning). Wordt gebouwd uit code en libraries. | bevestigd |
| Service<br/>`Service` | Service (CDEvents) | Draait in een container. | bevestigd |
| Kubernetes-cluster<br/>`KubernetesCluster` | Kubernetes cluster; de facto standaard | Waar containers draaien. | concept |
| Testsoort<br/>`TestType` | geen; eigen term | Een soort test, zoals unit of contract. | concept |
| Architectuurstijl<br/>`ArchitectureStyle` | geen; eigen term | Zoals monoliet of microservices. | concept |
| Objective<br/>`Objective` | Objective (OKR) | Het doel bij de intentie. Valideren: is product gelijk aan intent? | concept |
| Key performance indicator (KPI)<br/>`KeyPerformanceIndicator` | Key result (OKR), service level indicator (OpenSLO) | Een meting bij het product en bij de FCD-producten. Verifiëren: werkt het product goed? | concept |
| Interface<br/>`API` | API (Backstage) | Het contract tussen deelproducten. | opgenomen |
| Keten<br/>`ValueStream` | Value stream (IT4IT) | De keten waarin waarde naar de persona stroomt. | opgenomen |
| Soort werk<br/>`WorkItemType` | Flow item (Flow Framework) | Zoals feature, defect, risk of debt. | opgenomen |
| Key result<br/>`KeyResult` | Key result (OKR) | Het meetbare resultaat bij een objective. | opgenomen |
| Release<br/>`Release` | Release (ITIL) | Een release van een deelproduct: gepland of ongepland (spoed). Hoe een release is samengesteld, is een modelkeuze. | opgenomen |
| Deployment<br/>`Deployment` | Deployment (Port, OpenTelemetry) | Eén deployment zet één versie van één deelproduct op één omgeving. | bevestigd |
| Service level objective<br/>`ServiceLevelObjective` | SLO (OpenSLO) | De afgesproken kwaliteit van een service. | opgenomen |
| Kwetsbaarheid<br/>`Vulnerability` | Vulnerability (CycloneDX) | Een bekende kwetsbaarheid in een component. | opgenomen |
| Licentie<br/>`License` | License (CycloneDX) | De licentie van open source software of een library. | opgenomen |
| Incident<br/>`Incident` | Incident (ITIL) | Een verstoring voor de persona. | opgenomen |
| Change<br/>`Change` | Change (ITIL) | Een wijziging in productie. | opgenomen |
| Rol<br/>`Role` | Business role (ArchiMate) | Zoals product owner of platform engineer. Kan aan een mens of een AI-agent hangen. | opgenomen |
| Doelgroep<br/>`TargetGroup` | geen; eigen term | Een groep persona's. | opgenomen |
| Fabriek<br/>`Factory` | geen; eigen term | De standaard die het platformteam levert, zoals de golden pipeline. | opgenomen |
| Branchingstrategie<br/>`BranchingStrategy` | geen; eigen term | Zoals trunk-based of GitFlow. | opgenomen |
| Gebeurtenis<br/>`Event` | Event (CDEvents) | Zoals een gestarte pipeline of een nieuwe kwetsbaarheid. | opgenomen |
| Artefact<br/>`Artifact` | Artifact (SLSA, CDEvents) | Wat de pipeline bouwt, zoals een container-image. | opgenomen |
| Pipeline<br/>`Pipeline` | Pipeline, PipelineRun (CDEvents) | Een groep pipeline-acties in een vaste volgorde, zoals de golden pipeline. | opgenomen |
| Backlog<br/>`Backlog` | Product backlog (Scrum, IT4IT) | Waar de intentie landt voordat het werk wordt. | opgenomen |

