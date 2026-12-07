---
title: "The FCD model"
---

:::note[In progress]
Inventory, far from complete. Grow through doing.
:::

The FCD model is one language for humans and machines: the objects of FCD and how they relate, using the words the market already knows. It is the starting point for your FCD.

Each object lists its market term and its name in the code (English). The full list is [at the bottom](#the-objects).

## Context

Context is not an object, but how the whole is filled in: what you are and what you want. You look along three axes: People, Process and Product. Every object has one or more of these labels: labels, not a hierarchy, just like the perspectives of a policy.

| Axis | Examples |
|---|---|
| People | startup, SME, enterprise; tribe, squads, teams |
| Process | no process, waterfall, agile, scrum, CI/CD |
| Product | architecture, platform, containers, requirements |

Your answers are recorded as properties of your FCD in the declarative file. How you fill them in together is described in [your FCD model](jouw-fcd-model.md).

People, Process, Product applies at every level. The product of one level carries the process of the next, up to the work process of the user. That is what you do it for: the user is at the centre of the [talking picture](verhaal-presentatie.md).

| Level | People | Process | Product (owner of) |
|---|---|---|---|
| User | The user | Work process | Uses the product |
| Product squads | Humans and AI agents | FCD | The product, running |
| FCD squad | Humans and AI agents: platform, CI/CD, observability, SRE and Ops | FCD | The FCD products, running |

- **Two kinds of product:** the FCD products (such as FCD-pipeline and FCD-dashboard) and the product for the user.
- **Process is more than FCD:** the work process of the user is part of it too.

## Ownership

- **Owner of, not made with.** Whoever makes something remains responsible.
- **A human is the owner.** They can delegate the implementation to a squad; that squad has autonomy in the how, within the policies. In fcd-labs sim007 is the owner, the FCD squad does the implementation.
- **Owner of the work process:** the user, or the user's business. That depends on the context.

## Policies

The basis is the policy: testable, in a step, at a gate or by a human. A policy belongs to at least one principle (the why) and to at least one perspective (the view).

1. The policy is the core. Principle and perspective are properties of the policy. Labels, not a hierarchy: nothing is inherited.
2. A policy also belongs to a place. End-to-end testing on Test and on Acceptance are two policies. The environment in the policy is optional: each FCD chooses whether to use it.
3. Comply or explain is done on a policy: an explain explains why a policy is not followed. There are two kinds: not applicable and deviation. A point of the base that is not yet correct or complete can also get an explain; the explain then goes along in the output.

A policy has one limit: passing is allowed with comply or explain. Your FCD can make a policy hard: then no explain is possible. That is recorded in its own YAML; the base is an example. An unplanned urgent release also goes through the pipeline.

## Principles

One principle is one statement: the why behind the policies. The principle says what and why, for every FCD. The policy is the concrete implementation in your FCD, with the decision in it.

1. A policy implements one or more principles. The same implementation for two principles is one policy with two principles (`principles`, a list).
2. Every principle has at least one policy. If you do not follow a principle, such as Kubernetes, it has a policy with an explain.

Comply or explain is done on the policies that implement the principle. The limits are in the policies; together they are the guardrails for AI. The principles of the base are shown in [the base as an example](#the-base-as-an-example).

## Perspectives

A perspective is a view on the circle, such as domain, testing or security. A policy belongs to one or more perspectives (`perspectives`, a list): labels, not a hierarchy. Agile/DevOps and AI can belong to any policy. All perspectives of the talking picture count, including the empty box: which perspective is missing for you?

## Steps and quality gates

A policy says what must hold. A step says how it happens. A step is carried out by the pipeline or by a human, and checks zero or one policy. There are two kinds of steps:

- **Steps that make.** They move the product forward and check no policy.
  - **Build:** code and open source libraries become one container.
  - **Deploy:** per subproduct. One deployment puts one version of one subproduct on one environment.
  - **Release:** per subproduct. One version of a subproduct becomes available to the user.
- **Steps that check.** Each step checks one policy, such as unit tests against Unit testing.

A quality gate is a moment where something may or may not pass. It checks against one or more policies; a policy can belong to more than one gate. A policy can also exist without a step, such as Database: PostgreSQL.

Containers have their own lifecycle within the subproduct. Container, subproduct and product each have their own version, in semantic versioning. A repository never crosses the boundary of a subproduct.

## The base as an example

:::note[To come]
This is where the picture of the base will go, generated from `fcd.fcd.yaml` in FCD-policy: the perspectives, principles, policies, quality gates and steps in one view.
:::

The base is an example, maintained in [FCD-policy](https://github.com/fcd-labs/fcd-policy). Your FCD starts from it and chooses comply or explain per policy.

## FCD criteria

Six criteria. They apply to the product and to FCD itself.

| FCD criterion | Dutch | ISO/IEC 25010:2023 |
|---|---|---|
| Reliable | Betrouwbaar | Functional suitability (correctness), compatibility, reliability, flexibility (scalability) |
| Secure and safe | Veilig | Security, safety |
| Complete | Volledig | Functional suitability (completeness) |
| Effective | Effectief | Functional suitability (appropriateness), interaction capability, maintainability (testability) |
| Efficient | Efficiënt | Performance efficiency |
| Budget | Budget | none: no money, no product and no FCD |

Changeability is not an FCD criterion. The product is made again from the intent; what survives that (interfaces, contracts and data) falls under reliable and complete.

## Verify and validate

"Test" carries two meanings. FCD borrows the well-known terms.

| | Checks | Measured with | Applies to |
|---|---|---|---|
| Verify | Does the product work well? | Service level objectives | The products and the FCD products |
| Validate | Does the product equal the intent? | Objective and key results | The intent |

Both happen continuously, not at two moments. The evidence is created at every step: continuous compliance instead of an audit afterwards.

For people there is a snapshot at a chosen moment, for history and trend analysis. The data produces the snapshot, not the other way round.

## Entity relationship model

Everything in one view, as a summary of this page. First the confirmed relationships.

```mermaid
erDiagram
    DOMAIN ||--|{ PERSONA : "has"
    SQUAD ||--|{ TEAM : "consists of"
    SQUAD }|--|| DOMAIN : "works for"
    DEVIATION }o--|| POLICY : "explains"
    SQUAD ||--|{ SUBPRODUCT : "owns"
    PRODUCT ||--|{ SUBPRODUCT : "consists of"
    SUBPRODUCT ||--|{ CONTAINER : "consists of"
    SERVICE }|--|| CONTAINER : "runs in"
    SQUAD ||--o{ HUMAN : "has member"
    SQUAD ||--o{ AI_AGENT : "has member"
    HUMAN ||--o{ DEVIATION : "approves"
    SUBPRODUCT ||--|{ REPOSITORY : "has"
    REPOSITORY ||--|{ SERVICE : "holds the code of"
    DEPLOYMENT }o--|| SUBPRODUCT : "puts a version of"
    DEPLOYMENT }o--|| ENVIRONMENT : "on"
    RELEASE }o--|| SUBPRODUCT : "is a release of"
    CONTRACT }o--|{ SUBPRODUCT : "is an agreement between"
    REGISTRY ||--o{ CONTAINER : "keeps every version of"
```

Model choices: one or more personas per domain, and one monorepo per subproduct or one repository per service.

### Policies, principles and perspectives

Concept: these relationships are still to be confirmed.

```mermaid
erDiagram
    POLICY }|--|{ PERSPECTIVE : "belongs to"
    PRINCIPLE }o--o{ PRINCIPLE : "is part of"
    POLICY }|--|{ PRINCIPLE : "fills in"
    POLICY ||--o{ DECISION : "contains"
    POLICY }o--o| ENVIRONMENT : "applies in"
    POLICY }o--o| SUBPRODUCT : "applies to"
    POLICY }o--o| WAY_OF_WORKING : "applies to"
    STEP }o--o| POLICY : "checks"
    QUALITY_GATE }o--|{ POLICY : "checks"
    STEP }o--o| QUALITY_GATE : "belongs to"
    QUALITY_GATE }o--o{ STEP : "comes before"
    PIPELINE ||--|{ STEP : "contains, in order"
    DEVIATION }o--|| POLICY : "explains"
```

## The objects

Status *confirmed*: description confirmed. Status *concept*: description still to be confirmed. Status *included*: included as an object, description still to be confirmed. Below each object is its name in the code. The labels People, Process and Product are explained under [Context](#context).

| Object | Market term | Description | Status | Labels |
|---|---|---|---|---|
| Persona<br/>`Persona` | Person (C4) | The user of the product, who must be at ease. | confirmed | People |
| Domain<br/>`Domain` | Domain (Backstage) | The domain of the persona. | confirmed | People, Product |
| Organisation<br/>`Organization` | Group (Backstage) | The organisation, such as tribe and squad. | confirmed | People |
| Tribe<br/>`Group` (type: tribe) | Group of teams, tribe (Spotify model) | A group of squads around the personas of a (sub)domain. Can be the owner. | confirmed | People |
| Squad<br/>`Group` (type: squad, `kind`, `composition`) | Team (Team Topologies), squad (Spotify model) | Small and autonomous in the how. Consists of teams working on custom software for one domain. Owns (`owner`) a (sub)product. Has its own name, not that of the product: ownership can move. Kind (`kind`): product squad, owner of a (sub)product for the users; or FCD squad, owner of the FCD products for the other squads. Composition: humans, humans and AI agents, or AI agents only. | confirmed | People |
| Human<br/>`Human` | User (Backstage), Person | A human in the organisation, such as a product owner or developer. Can be owner and approve. Member of a squad. | confirmed | People |
| AI agent<br/>`AIAgent` | no fixed term; own object | An AI agent doing work in a squad, such as building, testing or reviewing. Cannot be owner and cannot approve. | confirmed | People |
| Principle<br/>`Principle` | Principle (Corporate Governance Code, ArchiMate, TOGAF) | One guiding statement, with what and why, for every FCD. A property of the policy. Can be part of other principles. Has at least one policy; no explain of its own. | confirmed | People, Process, Product |
| Policy<br/>`Policy` | Policy (policy as code); common control (control mapping) | The core: the concrete implementation of one or more principles (`principles`) in an FCD-‹name›, with the decision in it. Belongs to one or more perspectives (`perspectives`). Optionally with the environment where it applies. Passing is allowed with comply or explain, unless the FCD-‹name› makes the policy hard. A quality gate checks against it. | concept | People, Process, Product |
| Deviation<br/>`Explanation` | PolicyException (Kyverno) | The explain for a policy. A separate object that refers to exactly one policy; the views show it under that policy. Two kinds: not applicable (the policy does not fit) and deviation (the policy fits, but is deliberately not followed). With reason, approver and end date, also for not applicable. The approver is always a human: the owner. | confirmed | People, Process |
| Team<br/>`Group` (type: team) | Group, kind team (Backstage) | Who does the work. Kinds are possible. | concept | People |
| Product<br/>`Product` | System | Subproducts together form a product. Own version (semantic versioning). | confirmed | Product |
| Subproduct<br/>`SubProduct` | System | The unit of deployment and of release. Consists of one or more containers. A squad owns it. Own version (semantic versioning). Has one or more repositories. | confirmed | Product |
| Step<br/>`Step` | Step, stage (CI/CD); TaskRun within PipelineRun (CDEvents) | A step in the circle: the how. Carried out by the pipeline or by a human. Checks zero or one policy (`policy`). | concept | Process |
| Environment<br/>`Environment` | Environment (CDEvents) | Where a subproduct lands. | concept | Product |
| Quality gate<br/>`QualityGate` | none; own term | A moment where something may or may not pass. Checks against one or more policies (`policies`). | concept | Process |
| Perspective (*perspectief*)<br/>`Perspective` | Viewpoint (ISO/IEC/IEEE 42010) | A way of looking, such as domain, testing or security. A property of the policy: in the file a list on the policy (`perspectives`), labels, not a hierarchy. All perspectives of the talking picture, including the empty box. | concept | People, Process, Product |
| Decision (*keuze*)<br/>`Decision` | Architecture Decision Record (ADR) | A decision within a policy, such as PostgreSQL or Playwright. A policy has zero or more decisions. | concept | Process, Product |
| Way of working<br/>`WayOfWorking` | Way of Working (OMG Essence) | How your FCD works: the pipeline, the policies and the deviations. FCD-demo is a way of working. | concept | People, Process |
| Dashboard<br/>`Dashboard` | none; own term | Shows how things are going. | concept | Process, Product |
| Repository<br/>`Repository` | Source (SLSA) | Where the code of one or more services of one subproduct lives. Never crosses the boundary of a subproduct. | confirmed | Product |
| Open source software (OSS)<br/>`OpenSourceComponent` | Component (CycloneDX) | Open source components in use. Your own code can be open source too. | concept | Product |
| Library<br/>`Library` | Component, kind library (CycloneDX) | A library a subproduct uses. Can be open source. | concept | Product |
| Container<br/>`Container` | Container; de facto standard | A service runs in it. Own version (semantic versioning). Built from code and libraries. | confirmed | Product |
| Service<br/>`Service` | Service (CDEvents) | Runs in a container. | confirmed | Product |
| Kubernetes cluster<br/>`KubernetesCluster` | Kubernetes cluster; de facto standard | Where containers run. | concept | Product |
| Test type<br/>`TestType` | none; own term | A kind of test, such as unit or contract. | concept | Process |
| Architecture style<br/>`ArchitectureStyle` | none; own term | Such as monolith or microservices. | concept | Product |
| Objective<br/>`Objective` | Objective (OKR) | The goal with the intent. Validate: does the product equal the intent? | concept | People, Product |
| Contract<br/>`Contract` | API contract (OpenAPI, Pact) | The agreement on the API between two subproducts. Tested on both sides. Contract first. | concept | Process, Product |
| Registry<br/>`Registry` | Container registry (OCI) | Where every container is kept with its own version. Deploying takes the container from here. | concept | Product |
| Value stream<br/>`ValueStream` | Value stream (IT4IT) | The chain in which value flows to the persona. | included | People, Process |
| Work item type<br/>`WorkItemType` | Flow item (Flow Framework) | Such as feature, defect, risk or debt. | included | Process |
| Key result<br/>`KeyResult` | Key result (OKR) | The measurable result of an objective. | included | People, Product |
| Release<br/>`Release` | Release (ITIL) | A release of a subproduct: planned or unplanned (urgent). How a release is composed is a model choice. | included | Process |
| Deployment<br/>`Deployment` | Deployment (Port, OpenTelemetry) | One deployment puts one version of one subproduct on one environment. | confirmed | Process |
| Service level objective<br/>`ServiceLevelObjective` | SLO (OpenSLO) | The agreed quality of a service, with the product and with the FCD products. Verify: does the product work well? | included | Process, Product |
| Vulnerability<br/>`Vulnerability` | Vulnerability (CycloneDX) | A known vulnerability in a component. | included | Product |
| Licence<br/>`License` | License (CycloneDX) | The licence of open source software or a library. | included | Product |
| Incident<br/>`Incident` | Incident (ITIL) | A disruption for the persona. | included | Process, Product |
| Change<br/>`Change` | Change (ITIL) | A change in production. | included | Process |
| Role<br/>`Role` | Business role (ArchiMate) | Such as product owner or platform engineer. Can belong to a human or an AI agent. | included | People |
| Target group<br/>`TargetGroup` | none; own term | A group of personas. | included | People |
| Factory (*fabriek*)<br/>`Factory` | none; own term | The standard the FCD squad provides, such as the golden pipeline. | included | Process, Product |
| Branching strategy<br/>`BranchingStrategy` | none; own term | Such as trunk-based or GitFlow. | included | Process |
| Event<br/>`Event` | Event (CDEvents) | Such as a started pipeline or a new vulnerability. | included | Process |
| Artefact<br/>`Artifact` | Artifact (SLSA, CDEvents) | What the pipeline builds, such as a container image. | included | Product |
| Pipeline<br/>`Pipeline` | Pipeline, PipelineRun (CDEvents) | A group of steps in a fixed order, such as the golden pipeline. | included | Process |
| Backlog<br/>`Backlog` | Product backlog (Scrum, IT4IT) | Where the intent lands before it becomes work. | included | Process |

