# FCD-labs: de gezamenlijke regels

Voor alle repositories van fcd-labs. Dit is de enige bron; elke repository verwijst hierheen en heeft daaronder alleen wat daar geldt.
De repositories staan naast elkaar in één map, ook in de cloud. Ontbreekt een repository die je nodig hebt, haal die dan eerst op.
Een blijvende afspraak komt hier of in de `CLAUDE.md` van de repository, niet in het geheugen van Claude: dat is per werkplek anders.

## GitHub is de waarheid
- Wat niet op GitHub staat, bestaat niet. sim007 werkt op de Mac (lokale sessie) en op mobiel (cloudsessie), met dezelfde regels.
- **Alleen `main` en tags.** Maak op GitHub geen branches en geen pull requests, ook niet als dat de standaard van de sessie is.
- **Explain:** Dependabot maakt wel branches en pull requests (goedgekeurd door sim007, 25 december 2026). Neem een update over met een push naar `main`.
- **Begin** met de laatste `main` ophalen. Staat er nog werk dat niet gepusht is, meld dat eerst.
- **Eindig** met een voorstel om te committen en te pushen. Zeg wat nog niet op GitHub staat.
- Nooit een force-push. Is `main` op GitHub verder, haal die dan eerst op.
- **Versietags** (`v<versie>`) zet een GitHub Action zodra de versie op `main` verandert, ook vanaf mobiel (`.github/workflows/tag.yml` in `fcd`). Een versie vraagt een kop in `CHANGELOG.md`. Een andere tag zetten kan niet vanuit de cloud. Meld dat dan aan sim007.
- **Geen prompts kopiëren.** Een opdracht voor later of voor de andere werkplek staat in `doc/changes/` van de repository, of in een issue. sim007 noemt alleen de naam of het nummer.

## Bronnen
Zoek het hier op en neem het niet over:
- Woorden: `fcd/src/content/docs/terminologie.md`.
- Het FCD-model: `fcd/src/content/docs/model.mdx`.
- FCD-basis: `fcd-studio/fcd-basis/fcd/fcd-basis.fcd.yaml`.

## Repositories

| Repository | Wat | Status |
|---|---|---|
| `fcd` | FCD-model, declaratieve bestanden (`fcd/*.fcd.yaml`), site | actief |
| `fcd-studio` | subproduct FCD-studio, met FCD-basis | actief |
| `fcd-pipeline`, `fcd-dashboard` | subproducten van FCD, voor alle showcases | actief |
| `fcd-policy` | voorganger van FCD-studio | vervangen |
| `fcd-demo` | showcase, het experiment | bevroren, referentie |
| `fcd-classic`, `fcd-ideal` | showcases | placeholder |
| `sk-bestellen` | subproduct Bestellen van ShowKitchen, met de stubs | actief |
| `.github` | organisatiepagina | actief |

De volgende showcase is FCD-startup; die heeft nog geen repository.
Een nieuwe repository maak je met `scripts/repository.sh create` in `fcd`, nooit met de hand; `scripts/repository.sh check` controleert ze allemaal (skill `nieuwe-repository`).
Een repository gaat nooit over de grens van een subproduct heen.

## Werkwijze
- **Eerst een voorstel, dan pushen.** De repositories zijn openbaar: wat gepusht is, is gezien.
- Commit en push alleen als sim007 dat zegt. Eén akkoord geldt voor één push.
- Draai vóór de push de controles van de repository. Lukt dat niet of zijn ze rood, zeg dat en push niet zonder akkoord.
- Bouw wat in de intent staat, niet meer. Ontbreekt er iets of is het onduidelijk: niet zelf invullen, maar voorleggen of een issue maken.
- Technische keuzes die niet in de policies staan: eerst voorleggen. Dat geldt ook voor gedrag, schermen en platen. Zeg erbij wat je eigen keuze is.
- `fcd` (het model, de declaratieve bestanden, de site) wijzigt alleen na akkoord van sim007. Een wens uit een andere repository wordt een issue in `fcd`.
- Gebruik de merge-knop van GitHub niet: die zet de profielnaam in de commit.
- Elke wijziging: een regel in `CHANGELOG.md`, als de repository die heeft. Een security-actie: ook in `SECURITY.md`.

## Namen
- **sim007** is de eigenaar en keurt goed. Nergens een echte naam.
- Elke commit staat op naam van `sim007` met het GitHub-noreply-adres, ook vanuit de cloud. Zet vóór de eerste commit `git config user.name sim007` en `git config user.email 7187405+Sim007@users.noreply.github.com`. Neem geen adres over uit `git log`.

## Woorden
- Gebruik de woorden van de terminologie, zoals intent, subproduct, policy, principle, explain, stap en quality gate.
- Niet: deelsysteem, deelproduct (is subproduct), kader (is principle of policy), mensgate, procesplaat, project (een product is nooit af).

## Bestanden en code
- Bestanden in het Nederlands. Code in het Engels, ook variabelen en commentaar.
- Open source: code onder MIT. Noem bij een nieuwe tool of library de licentie.

## Veiligheid
- Geen wachtwoorden, sleutels, tokens, namen van klanten of privé-adressen in de code. Controleer dit vóór elke push.
- Geen code uit pull requests van anderen automatisch draaien.
