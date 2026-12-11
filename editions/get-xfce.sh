#!/usr/bin/env bash
# Read the published Xfce archive into a new directory and check the extracted disk.
set -euo pipefail
tag=${1:?Specify the release tag for an OpenBSD Xfce desktop}
destination=${2:?Specify a new directory for the original disk}
[[ $tag =~ ^[A-Za-z0-9][A-Za-z0-9._/-]*$ ]]
mkdir "$destination"
cd "$destination"
gh release download "$tag" --repo "$GITHUB_REPOSITORY" \
  --pattern '*.zip' --pattern '*.z[0-9][0-9]' \
  --pattern SHA256SUMS-downloads.txt --pattern 'OpenBSD-8.0-Xfce-amd64.zip.sha256'

# The original single-volume release used a separate checksum file.
checksums=SHA256SUMS-downloads.txt
if [[ ! -s "$checksums" ]]; then
  checksums=OpenBSD-8.0-Xfce-amd64.zip.sha256
fi
sha256sum --check --strict "$checksums"
archive=(*.zip)
[[ ${#archive[@]} == 1 && -s "${archive[0]}" ]]
if [[ $tag == openbsd-8.0-xfce-45744114013-1 ]]; then
  printf '%s  %s\n' cd167fa9a918dd5b3ac4e2b8d98061e157c6c8e4779dad49f693c60fbbb557b2 OpenBSD-8.0-Xfce-amd64.zip | sha256sum --check
fi
disk=OpenBSD-8.0-Xfce-amd64.vdi
7z t -bd "${archive[0]}"
7z x -so "${archive[0]}" "$disk" > extracted.vdi
7z x -so "${archive[0]}" SHA256SUMS > disk-checksum.txt
[[ -s extracted.vdi ]]
mv extracted.vdi "$disk"
sha256sum "$disk" | cmp - disk-checksum.txt
mv disk-checksum.txt SHA256SUMS
# The earliest Xfce releases issued their own passwords. Only the password
# reset workflow needs this old file. The current archives never contain it.
if 7z l -slt "${archive[0]}" | grep -Fx 'Path = FIRST-LOGIN.txt' >/dev/null; then
  umask 077
  7z x -so "${archive[0]}" FIRST-LOGIN.txt > legacy-credentials.txt
fi
