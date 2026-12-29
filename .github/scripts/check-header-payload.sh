#!/usr/bin/env bash
set -euo pipefail
test "$#" -eq 1
docker run --rm --pull=never --network none --read-only --cap-drop=ALL --security-opt=no-new-privileges --entrypoint /bin/bash "$1" -ec '
 set -euo pipefail
 inventory=$(dpkg-query -W -f="\${db:Status-Abbrev} \${binary:Package}\n")
 if grep -E "^ii[[:space:]]+linux-(image|modules)([-:]|$)" <<<"$inventory" >/dev/null; then exit 1; fi
 for d in /boot /lib/modules /usr/lib/modules; do
  if test -d "$d" && test -n "$(find "$d" -type f -print -quit)"; then exit 1; fi
 done
 dpkg-query -W -f="package\t\${binary:Package}\t\${Version}\n" linux-libc-dev
 dpkg-query -L linux-libc-dev | LC_ALL=C sort | while IFS= read -r path; do
  if test -f "$path"; then
   # Fail if the first bytes cannot be read. The minimal builder has no file(1).
   magic=$(od -An -N4 -tx1 -- "$path" | tr -d "[:space:]")
   sum=$(sha256sum -- "$path" | cut -d " " -f1)
   printf "file\t%s\t%s\t%s\n" "$path" "$sum" "$magic"
  fi
 done
' | python3 -B .github/scripts/verify-header-payload.py
