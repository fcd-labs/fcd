---
title: "Terminology"
---

Borrow words where the market has them, only add what the market lacks. The market term per object is in [the FCD model](model.md). Dutch terms in italics.

## Full Circle Delivery

| Term | Meaning |
|---|---|
| Full Circle Delivery (FCD) | The term for the whole: the full circle, not just continuous delivery. A way of working, not a framework. Not software development lifecycle. |
| Circle | Intent → delivery → product → learning → intent again. |
| User (*gebruiker*) | Who uses the product. Not customer: that is the business. |
| Senang | At ease, satisfied. Now and later. |
| Perspective | A view on the circle. A policy belongs to one or more perspectives: labels, not a hierarchy. In the file `perspectives`. |
| Principle | One guiding statement: the why behind the policies. It stays valid, even when the technology changes. Not a standard (straitjacket), not an agreement (non-committal). In the code `Principle`. |
| Comply or explain | You follow the policy, or you explain why not. An explain can also be given for a point of the base that is not yet correct or complete. |
| Policy | The concrete implementation of one or more principles in an FCD-‹name›, with the decision in it. Passing is allowed with comply or explain, unless the FCD-‹name› makes the policy hard: then no explain is possible. A quality gate checks against it. In the code `Policy`. |
| Guardrail | Collective word for the limits in the policies. Not an object. |
| Step (*stap*) | One step in the circle: the how. Carried out by the pipeline, such as building or deploying, or by a human, such as going through the policies together. Checks zero or one policy. In the code `Step`. |
| Quality gate | A moment where something may or may not pass. Checks one or more policies. In the code `QualityGate`. |
| Decision (*keuze*) | A decision within a policy, such as PostgreSQL or Playwright. In the code `Decision`. |
| Explain | Explains why a policy is not followed: a separate object that refers to exactly one policy. Two kinds: not applicable and deviation. A human approves it: the owner. In the code `Explanation`. |
| Base (*basis*) | The base is FCD-basis: all master data, such as perspectives, principles, policies, steps and quality gates. Maintained in FCD-studio (coming) by sim007, the owner. An FCD-‹name› starts from it. |
| FCD-basis | The showcase with the whole base, so all policies. Owner: sim007. Lives in FCD-studio (coming). |
| Owner of FCD-‹name› | The person who owns an FCD-‹name›. Makes it together with sim007 first, then maintains it on their own. |
| FCD model | One language for humans and machines: the objects of FCD and how they relate. The starting point for every FCD-‹name›. Not CD model. |
| Your FCD model | Your implementation of the FCD model: principles with policies, decisions and explains. Where you are, where you want to go, which perspective needs attention. |
| FCD-‹name› | One filled-in FCD with its own name, such as FCD-startup. In running text it is called your FCD. Your FCD showcase is the product. Starts from the base, which is an example, and records in its own YAML comply or explain per policy, and which policies are hard. Examples: FCD-startup, FCD-classic and FCD-ideal. The repo is called fcd-‹name›. |
| Declarative file | Your FCD model captured: what and why, reproducible. It produces the pictures, not the other way round. |
| FCD language (*FCD-taal*) | One language for people and machines: the words and rules of the FCD model (intent, subproduct, principle, quality gate), using words the market already knows. The declarative file (`*.fcd.yaml`, `apiVersion: fcd/v0`) is the FCD language for machines. |
| Continuous delivery | A perspective within FCD: there is always a working path to production. |
| Backlog | What the FCD model asks for and is not yet filled in. Not "gaps". |
| FCD criteria | Reliable, secure and safe, complete, effective, efficient and budget. For the product and for FCD. |

## From intent to product

| Term | Meaning |
|---|---|
| Intent | What the user wants, from the persona: persona and user story, why (objective), measure (key result), the steps of the user. Intent is intent, not a norm. |
| Persona | The user of the product. |
| Product | Subproducts together form a product. It runs in production. |
| Subproduct | The unit of deployment and of release. Consists of one or more containers, each with its own lifecycle. A squad owns the implementation. |
| Container | A service runs in it. Built from code and libraries. |
| Build, deploy, release | The steps that make. Building delivers a container, deploying puts a subproduct on an environment, releasing makes a version of a subproduct available to the user. |
| Squad | Small and autonomous in the how, owns the implementation of a (sub)product. Has its own name, not that of the product: ownership can move. Composition: humans, humans and AI agents, or AI agents only. |
| Product squad (*productsquad*) | A squad that owns the implementation of a (sub)product, for the users. |
| FCD squad (*FCD-squad*) | A squad that owns the implementation of the FCD subproducts (platform, FCD-pipeline, FCD-dashboard, Ops and SRE), for the other squads. |
| Tribe | A group of squads around the personas of a (sub)domain. Can own the implementation. |
| Contract | The agreement between subproducts. Contract first; the schema is part of the contract. |
| Registry | Where every container is kept with its own version. |
| Output | The software. |
| Outcome | What it delivers for the user. |

## Ownership and checking

| Term | Meaning |
|---|---|
| Context | Not an object, but how the whole is filled in: what you are and what you want, along People, Process and Product. |
| Label | People, Process or Product. An object has one or more labels: not a hierarchy. |
| People, Process, Product | Applies at every level. The product of one level carries the process of the next, up to the work process of the user. |
| Work process (*werkproces*) | The process of the user. Owner: the user or the user's business. |
| FCD subproducts (*FCD-subproducten*) | The subproducts of the product FCD: FCD-studio (coming), FCD-pipeline and FCD-dashboard. Squads work with them. Running FCD. |
| FCD-studio | Coming. The subproduct of FCD in which sim007 maintains FCD-basis, and in which an owner makes and maintains their FCD-‹name›. Also makes the pictures. Replaces FCD-policy, its predecessor. |
| FCD-pipeline, fcd-pipeline, pipeline | The product, the repo, the concept. Likewise FCD-dashboard, fcd-dashboard, dashboard. |
| Owner of | Not "made with": whoever makes something remains responsible. A human is the owner and can delegate the implementation to a squad. |
| Verify (*verifiëren*) | Does the product work well? Measured with service level objectives, for the products and the FCD subproducts. Continuously. |
| Validate (*valideren*) | Does the product equal the intent? Measured with the objective and the key results. Continuously. |
| Snapshot (*momentopname*) | The status at a chosen moment, generated from the data. For history and trend analysis. |

## Showcases

| Term | Meaning |
|---|---|
| Showcase | Shows working how it can be done. It opens the conversation. |
| ShowKitchen | The product in the showcases: software as a service for restaurants. |
| FCD-basis, FCD-startup, FCD-classic, FCD-ideal, FCD-demo | The five showcases: the same product, ShowKitchen, in different ways of working. FCD-basis has all policies and lives in FCD-studio (coming). The others have their own repository fcd-X; the product is in sk-*, such as sk-bestellen. FCD-demo is the bottom-up experiment: frozen, and it keeps its old pictures. |

## Pictures

Six pictures form the route, one is for reference. See [Pictures](platen.md).

| Picture | Meaning |
|---|---|
| Talking picture FCD (*Praatplaat FCD*) | Why FCD? The story, for the conversation. Made by hand. |
| Product picture ShowKitchen (*Productplaat ShowKitchen*) | What do you do it for? What the user gets. Belongs to the product. |
| Overview picture FCD-basis (*Overzichtsplaat FCD-basis*) | Coming. What is possible? The whole base, complete. An example: the picture of the base in [the FCD model](model.md). |
| Steps picture to FCD-‹name› (*Stappenplaat naar FCD-‹naam›*) | Coming. How do I get there? The route for the owner, also for sim007. |
| Overview picture FCD-‹name› (*Overzichtsplaat FCD-‹naam›*) | Coming. What do I choose? The choices of the owner. The same kind of picture as the Overview picture FCD-basis. For FCD-demo that was the Full Circle Delivery picture. |
| Check picture FCD-‹name› (*Checkplaat FCD-‹naam›*) | Coming. Is it right and complete? Picture or status follows from the intent of FCD-studio. |
| Product picture FCD (*Productplaat FCD*) | Coming. Reference: what is where? One product FCD, with the subproducts, the repos and the flow. |

All pictures except the Talking picture FCD are generated from a declarative file. The product makes the Product picture ShowKitchen; FCD-studio (coming) makes the others.
