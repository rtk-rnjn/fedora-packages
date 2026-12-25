#!/usr/bin/env bash
 
set -euo pipefail
name=lazydocker
spec=$name/$name.spec
 
tag=$(git ls-remote --tags --refs "https://github.com/jesseduffield/$name" 'v*' |
      sed 's|.*refs/tags/||' | grep -E '^v[0-9]+(\.[0-9]+)+$' | sort -V | tail -n 1)
ver=${tag#v}
 
if grep -Eq "^Version:[[:space:]]+${ver//./\\.}$" "$spec"; then
  echo "Already at $ver"; exit 0
fi
 
sed -i -e "s/^Version:.*/Version:        $ver/" \
       -e "s/^Release:.*/Release:        1%{?dist}/" "$spec"
 
copr-cli build --nowait "$name" "$spec"
