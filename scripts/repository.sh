#!/usr/bin/env bash
# Creates and checks the repositories of fcd-labs, so every repository has the same rules.
#   repository.sh create <name> "<description>" [--yes]   without --yes: preview only
#   repository.sh protect <name>                          turn on the protection of main
#   repository.sh check                                   check all repositories (read-only)
# Needs git, gh (signed in) and bash 3.2 or newer.
set -euo pipefail

ORG=fcd-labs
OWNER=sim007
EMAIL=7187405+Sim007@users.noreply.github.com
RULESET=main-beschermd
FCD_DIR=$(cd "$(dirname "$0")/.." && pwd)
ROOT=${FCD_LABS_ROOT:-$(dirname "$FCD_DIR")}

die() { echo "✗ $*" >&2; exit 1; }
usage() { sed -n '2,6s/^# \{0,1\}//p' "$0"; exit 1; }

write_files() { # dir name description
  cat >"$1/CLAUDE.md" <<EOF
# $2

@../fcd/CLAUDE.md

Hierboven horen de gezamenlijke regels van fcd-labs te staan. Zie je ze niet, haal dan eerst \`fcd\` op naast deze repository (\`git clone https://github.com/$ORG/fcd.git ../fcd\`) en lees \`../fcd/CLAUDE.md\` voordat je iets wijzigt.

$3
EOF
  printf '# %s\n\n%s\n\nOnderdeel van [Full Circle Delivery](https://%s.github.io/fcd/).\n' "$2" "$3" "$ORG" >"$1/README.md"
  cat >"$1/CHANGELOG.md" <<EOF
# Changelog

Alle wijzigingen per versie. Formaat: [Keep a Changelog](https://keepachangelog.com/nl/1.1.0/), versies: [semantic versioning](https://semver.org/lang/nl/).

## [Unreleased]

### Toegevoegd
- De repository, met de gezamenlijke regels van fcd-labs.
EOF
  cp "$FCD_DIR/LICENSE" "$1/LICENSE"
}

protect() { # name
  if [ "$(gh api "repos/$ORG/$1/rulesets" --jq "[.[] | select(.name == \"$RULESET\")] | length")" != 0 ]; then
    echo "✓ $1: $RULESET bestaat al"
    return
  fi
  printf '%s' "{\"name\":\"$RULESET\",\"target\":\"branch\",\"enforcement\":\"active\",\"bypass_actors\":[],\"conditions\":{\"ref_name\":{\"include\":[\"~DEFAULT_BRANCH\"],\"exclude\":[]}},\"rules\":[{\"type\":\"deletion\"},{\"type\":\"non_fast_forward\"}]}" |
    gh api -X POST "repos/$ORG/$1/rulesets" --input - --silent
  echo "✓ $1: main is beschermd"
}

create() { # name description [--yes]
  local name=${1:-} description=${2:-} confirm=${3:-} dir
  [ -n "$description" ] || usage
  [ -z "$confirm" ] || [ "$confirm" = --yes ] || usage
  printf '%s' "$name" | grep -qE '^(fcd|sk)-[a-z0-9]+(-[a-z0-9]+)*$' || die "de naam is fcd-<naam> of sk-<naam>, met kleine letters: '$name'"
  dir=$ROOT/$name
  [ ! -e "$dir" ] || die "$dir bestaat al"
  gh auth status >/dev/null 2>&1 || die "gh is niet ingelogd"
  ! gh api "repos/$ORG/$name" --silent 2>/dev/null || die "$ORG/$name bestaat al op GitHub"

  if [ "$confirm" != --yes ]; then
    echo "Voorbeeld, er is niets gemaakt:"
    echo "  openbare repository: https://github.com/$ORG/$name"
    echo "  omschrijving:        $description"
    echo "  map op deze Mac:     $dir"
    echo "  bestanden:           CLAUDE.md, README.md, CHANGELOG.md, LICENSE (MIT)"
    echo "  eerste commit:       $OWNER, direct op main"
    echo "  bescherming van main: geen force-push, niet te verwijderen"
    echo "Echt maken: zelfde opdracht met --yes"
    return
  fi

  mkdir "$dir"
  write_files "$dir" "$name" "$description"
  git -C "$dir" init -q -b main
  git -C "$dir" config user.name "$OWNER"
  git -C "$dir" config user.email "$EMAIL"
  git -C "$dir" add CLAUDE.md README.md CHANGELOG.md LICENSE
  git -C "$dir" commit -q -m "Start van $name, met de gezamenlijke regels"
  git -C "$dir" remote add origin "https://github.com/$ORG/$name.git"
  gh repo create "$ORG/$name" --public --description "$description" >/dev/null
  git -C "$dir" push -q -u origin main
  echo "✓ $name staat op GitHub"
  protect "$name"
  echo "Nog doen: een regel in de tabel Repositories van fcd/CLAUDE.md:"
  echo "| \`$name\` | $description | actief |"
}

check_one() { # name
  local name=$1 problems="" tmp branches strangers rules
  tmp=$(mktemp -d "${TMPDIR:-/tmp}/fcd-check.XXXXXX")
  if ! git clone -q --bare --filter=blob:none "https://github.com/$ORG/$name.git" "$tmp/repo" 2>/dev/null; then
    echo "✗ $name: niet op te halen"
    return 1
  fi
  if ! git -C "$tmp/repo" cat-file -e main:CLAUDE.md 2>/dev/null; then
    problems="$problems; geen CLAUDE.md"
  elif [ "$name" != fcd ] && ! git -C "$tmp/repo" show main:CLAUDE.md | grep -qx '@../fcd/CLAUDE.md'; then
    problems="$problems; CLAUDE.md verwijst niet naar fcd"
  fi
  git -C "$tmp/repo" cat-file -e main:LICENSE 2>/dev/null || problems="$problems; geen LICENSE"
  if rules=$(gh api "repos/$ORG/$name/rules/branches/main" --jq '[.[].type] | join(" ")' 2>/dev/null); then
    case " $rules " in *" deletion "*) ;; *) problems="$problems; main is te verwijderen" ;; esac
    case " $rules " in *" non_fast_forward "*) ;; *) problems="$problems; force-push op main kan" ;; esac
  else
    problems="$problems; bescherming niet te lezen"
  fi
  # Dependabot is an approved explain.
  branches=$(git -C "$tmp/repo" for-each-ref --format='%(refname:short)' refs/heads | grep -vE '^(main$|dependabot/)' | tr '\n' ' ' || true)
  [ -z "$branches" ] || problems="$problems; eigen branches: $branches"
  # Only known identities: report the number, never the name itself.
  strangers=$( { git -C "$tmp/repo" log --all --format='%an <%ae>%n%cn <%ce>'
    git -C "$tmp/repo" for-each-ref refs/tags --format='%(taggername) %(taggeremail)'; } | sort -u |
    grep -vxF -e "$OWNER <$EMAIL>" -e 'Claude <noreply@anthropic.com>' -e 'GitHub <noreply@github.com>' \
      -e 'dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>' -e ' ' -e '' | wc -l | tr -d ' ' || true)
  [ "$strangers" = 0 ] || problems="$problems; $strangers onbekende namen of adressen in commits of tags"
  if [ -n "$problems" ]; then echo "✗ $name: ${problems#; }"; return 1; fi
  echo "✓ $name"
}

check() {
  local names name out failed=0
  names=$(gh api --paginate "orgs/$ORG/repos?per_page=100" --jq '.[] | select(.archived | not) | .name' | sort)
  [ -n "$names" ] || die "geen repositories gevonden"
  out=$(mktemp -d "${TMPDIR:-/tmp}/fcd-check.XXXXXX")
  for name in $names; do
    { check_one "$name" || true; } >"$out/$name.txt" 2>&1 &
  done
  wait
  for name in $names; do
    cat "$out/$name.txt"
    grep -q '^✓' "$out/$name.txt" || failed=1
  done
  return $failed
}

case ${1:-} in
  create) shift; create "$@" ;;
  protect) [ -n "${2:-}" ] || usage; protect "$2" ;;
  check) check ;;
  *) usage ;;
esac
