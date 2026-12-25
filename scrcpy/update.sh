#!/usr/bin/env bash

set -euo pipefail
spec=scrcpy/scrcpy.spec

tag=$(curl -fsSL https://api.github.com/repos/Genymobile/scrcpy/releases/latest | jq -r .tag_name)
ver=${tag#v}

if grep -Eq "^Version:[[:space:]]+${ver//./\\.}$" "$spec"; then
  echo "Already at $ver"; exit 0
fi

sha=$(curl -fsSL "https://raw.githubusercontent.com/Genymobile/scrcpy/$tag/install_release.sh" |
      sed -n 's/^PREBUILT_SERVER_SHA256=//p')
[[ $sha =~ ^[0-9a-f]{64}$ ]] || { echo "Could not read checksum"; exit 1; }

sed -i -e "s/^Version:.*/Version:        $ver/" \
       -e "s/^Release:.*/Release:        1%{?dist}/" \
       -e "s/[0-9a-f]\{64\}  %{SOURCE1}/$sha  %{SOURCE1}/" "$spec"

copr-cli build --nowait scrcpy "$spec"
