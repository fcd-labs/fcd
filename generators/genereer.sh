#!/usr/bin/env bash
# Maakt de platen uit de declaratieve bestanden in fcd/.
# Het declaratieve bestand levert de plaat, niet andersom.
#
# Nodig: Python 3 met pyyaml en pillow, het lettertype Inter (otf)
# en de Fluent UI-iconen (npm install @fluentui/svg-icons).
#   FCD_FONTS  map met Inter-Regular.otf en Inter-Bold.otf
#   FCD_ICONS  map met de iconen (…/@fluentui/svg-icons/icons/)
#   FCD_VERSIONS  versions.env van het deelproduct (standaard ../sk-bestellen/versions.env)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p public/platen

python3 generators/fcd_plaat.py fcd/sk-bestellen.fcd.yaml public/platen/productplaat-sk-bestellen.svg "${FCD_VERSIONS:-../sk-bestellen/versions.env}"
python3 generators/fcd_fcdplaat.py fcd/fcd-demo.fcd.yaml public/platen/fcdplaat-fcd-demo.svg

# De basis: kopie uit FCD-policy (FCD_POLICY, standaard ../fcd-policy), dan de plaat.
generators/kopieer-basis.sh
python3 generators/fcd_basisplaat.py fcd/fcd.fcd.yaml public/platen/basisplaat-fcd.svg

# De guideline: welke platen er zijn, in welke volgorde, en wie ze maakt.
python3 generators/fcd_platen.py fcd/platen.fcd.yaml public/platen/platen-fcd.svg
