#!/usr/bin/env bash
# Verify one extracted disk on a fresh Ubuntu 24.04 GitHub Actions runner.
# editions/vbox.py registers a private copy and discards it after the test.
set -euo pipefail

edition=${1:?Specify the OpenBSD desktop to test}
disk=$(realpath -e -- "${2:?Specify the extracted VDI}")
evidence=${3:?Specify a directory for the test results}
case "$edition" in
  xfce|cwm) memory=3072 ;;
  gnome|plasma) memory=6144 ;;
  *) echo "Unknown OpenBSD edition: $edition" >&2; exit 1 ;;
esac
mkdir -p "$evidence"
if [[ ${COLLECTION_HOST_READY:-} != 1 ]]; then
  bash editions/host.sh
fi
bash editions/vbox-host.sh
export DESKTOP_PASSWORD=OpenSesame ROOT_PASSWORD=CheckOut_TheCrumbs.org
if [[ $edition == xfce ]]; then
  /usr/bin/python3 -u editions/legacy-proof.py "$disk" "$evidence"
else
  /usr/bin/python3 -u editions/check.py --system OpenBSD --edition "$edition" \
    --memory "$memory" --disk "$disk" --backend virtualbox --evidence "$evidence"
fi
for file in PACKAGES.txt verification.txt before-login.png desktop.png terminal.png; do
  if [[ ! -s "$evidence/$file" ]]; then
    echo "The OpenBSD $edition test did not produce $file." >&2
    exit 1
  fi
done
