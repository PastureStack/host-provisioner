#!/usr/bin/env bash
set -euo pipefail
test "$#" -eq 1
docker run --rm --network none --read-only --entrypoint /bin/bash "$1" -ec '
 set -euo pipefail
 if dpkg-query -W -f="\${db:Status-Abbrev} \${binary:Package}\n" | grep -E "^ii[[:space:]]+linux-(image|modules)([-:]|$)" >/dev/null; then exit 1; fi
 for d in /boot /lib/modules /usr/lib/modules; do
  if test -d "$d" && test -n "$(find "$d" -type f -print -quit)"; then exit 1; fi
 done
 dpkg-query -W -f="package\t\${binary:Package}\t\${Version}\n" linux-libc-dev
 dpkg-query -L linux-libc-dev | LC_ALL=C sort | while IFS= read -r path; do
  if test -f "$path"; then printf "file\t%s\t%s\t%s\n" "$path" "$(sha256sum "$path" | cut -d " " -f1)" "$(file -b "$path")"; fi
 done
' | python3 -B .github/scripts/verify-header-payload.py
