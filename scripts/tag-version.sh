#!/usr/bin/env bash
# Sets the version tag (v<version>) on the checked out commit of main. Used by .github/workflows/tag.yml.
#
#   scripts/tag-version.sh <version file>      run in the repository that gets the tag
#
#   BEFORE   the commit main was on before the push. The same version there: nothing to do.
#            Empty (started by hand): the version is tagged when it has no tag yet.
#
# A tag is never moved or removed. A tag says which version this is, not that the checks were green.
set -euo pipefail

file=${1:?version file, such as versions.env}
before=${BEFORE:-}

say() { printf '%s\n' "$*"; }
fail() { printf '::error::%s\n' "$*"; exit 1; }

value() { sed -n "s/^$1=//p" | head -1 | tr -d '\r'; }

higher() { # $1 > $2 (x.y.z)
  local a1 a2 a3 b1 b2 b3
  IFS=. read -r a1 a2 a3 <<<"$1"
  IFS=. read -r b1 b2 b3 <<<"$2"
  [ "$a1" -ne "$b1" ] && { [ "$a1" -gt "$b1" ]; return; }
  [ "$a2" -ne "$b2" ] && { [ "$a2" -gt "$b2" ]; return; }
  [ "$a3" -gt "$b3" ]
}

[ -f "$file" ] || fail "$file ontbreekt"
version=$(value SUBPRODUCT_VERSION <"$file")
name=$(value SUBPRODUCT <"$file")
[[ $version =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$ ]] || fail "SUBPRODUCT_VERSION in $file is geen versie (x.y.z): '$version'"
name=${name:-$(basename "$PWD")}
tag="v$version"

if [ -n "$before" ] && git cat-file -e "$before^{commit}" 2>/dev/null; then
  old=$(git show "$before:$file" 2>/dev/null | value SUBPRODUCT_VERSION || true)
  [ "$old" != "$version" ] || { say "Versie $version is niet gewijzigd: geen tag."; exit 0; }
fi

if git rev-parse -q --verify "refs/tags/$tag" >/dev/null; then
  say "Tag $tag bestaat al: niets gedaan."
  exit 0
fi

last=$(git tag --list 'v[0-9]*' --sort=-v:refname | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | head -1 || true)
if [ -n "$last" ] && ! higher "$version" "${last#v}"; then
  fail "Versie $version is lager dan de laatste tag $last: geen tag gezet."
fi
grep -qF "## [$version]" CHANGELOG.md 2>/dev/null || fail "CHANGELOG.md heeft geen kop voor $version: geen tag gezet. Vul hem aan en start deze Action met de hand."

git -c user.name=sim007 -c user.email=7187405+Sim007@users.noreply.github.com tag -a "$tag" -m "$name $version"
git push origin "refs/tags/$tag"
say "Tag $tag gezet op $(git rev-parse --short HEAD) ($name $version)."
