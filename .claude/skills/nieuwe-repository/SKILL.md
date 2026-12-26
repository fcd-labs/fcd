---
name: nieuwe-repository
description: Maak een nieuwe repository in fcd-labs, of controleer of alle repositories de gezamenlijke regels en de bescherming van main hebben. Gebruik deze skill als sim007 vraagt om een nieuwe repository, showcase of subproduct, of om de repositories te controleren.
---

# Nieuwe repository

Alles loopt via `scripts/repository.sh` in `fcd`. Maak een repository nooit met de hand.

## Maken
1. Vraag wat ontbreekt: de naam (`fcd-‹naam›` of `sk-‹naam›`) en één zin over wat erin komt.
2. Draai het voorbeeld en laat het aan sim007 zien: `scripts/repository.sh create <naam> "<omschrijving>"`.
3. Wacht op akkoord. De repository is meteen openbaar.
4. Draai dezelfde opdracht met `--yes`.
5. Zet de regel die het script geeft in de tabel Repositories van `CLAUDE.md` in `fcd`. Leg die wijziging voor en push na akkoord.
6. Draai `scripts/repository.sh check`.

Mislukt alleen de bescherming, draai dan `scripts/repository.sh protect <naam>`.

## Op mobiel
Kan de cloudsessie geen repository maken, maak dan een issue in `fcd` met de naam en de omschrijving. sim007 voert het op de Mac uit.

## Controleren
`scripts/repository.sh check` wijzigt niets. Meld wat het vindt en stel een oplossing voor; herstel niets zonder akkoord.
