---
title: "Showcases"
---

Een werkende showcase opent het gesprek. Je ziet hoe het kan werken en waar wijzigingen nodig zijn.

Vijf showcases, op verschillende manieren van werken. FCD-basis, FCD-startup, FCD-classic, FCD-ideal en FCD-demo hebben hetzelfde product, ShowKitchen.

| Showcase | Wat het laat zien | Status |
|---|---|---|
| [FCD-basis](basis.md) | De hele basis: alle policies. Eigenaar sim007; woont in FCD-studio. | komt |
| [FCD-startup](startup.md) | Een startup: dezelfde basis, met veel explains die een einddatum hebben. De eerste volgens de FCD-werkwijze. | placeholder |
| [FCD-classic](classic.md) | Zoals het vaak gaat: alle subproducten gaan samen naar productie. | placeholder |
| [FCD-ideal](ideal.md) | Zoals het kan: een subproduct gaat los naar productie. | placeholder |
| [FCD-demo](demo.md) | De kleinste way of working die de hele cirkel rond gaat. AI als versneller. | experiment, werkend |

Omdat product en intent gelijk blijven, vergelijk je alleen de manier van werken.

## ShowKitchen

Het product in elke showcase is [ShowKitchen](/fcd/showkitchen/): software as a service voor restaurants, van een leverancier.

Elke showcase is een FCD-‹naam›: de werkende showcase is het product. Hij heeft een eigen repository **fcd-X**, met de configuratie. Het product ShowKitchen is in elke showcase hetzelfde: één repository per subproduct, zoals **sk-bestellen**. FCD-pipeline en FCD-dashboard zijn ook voor elke showcase hetzelfde: [fcd-pipeline](https://github.com/fcd-labs/fcd-pipeline) en [fcd-dashboard](https://github.com/fcd-labs/fcd-dashboard).

## Uit het declaratieve bestand

Elke showcase is vastgelegd in declaratieve bestanden. De platen worden daaruit gegenereerd. Het declaratieve bestand levert de plaat, niet andersom.

Wat het FCD-model vraagt en nog niet is ingevuld, staat op de plaat als backlog. Met de schakelaar zie je de plaat met en zonder backlog.

De bestanden en de generatoren staan in de repository [fcd-labs/fcd](https://github.com/fcd-labs/fcd): `fcd/` en `generators/`.
