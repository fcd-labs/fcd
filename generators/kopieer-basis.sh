#!/usr/bin/env bash
# Kopieert de basis uit FCD-policy naar fcd/fcd.fcd.yaml.
# Eén richting: fcd-policy is de bron, fcd krijgt de kopie.
#   FCD_POLICY  map van de repository fcd-policy (standaard ../fcd-policy)
set -euo pipefail
cd "$(dirname "$0")/.."
bron="${FCD_POLICY:-../fcd-policy}"
sha="$(git -C "$bron" rev-parse --short HEAD)"
{
  echo "# Kopie uit fcd-policy, commit $sha. Niet met de hand wijzigen."
  cat "$bron/basis/fcd.fcd.yaml"
} > fcd/fcd.fcd.yaml
echo "fcd/fcd.fcd.yaml: kopie uit fcd-policy $sha"
