#!/bin/bash
# Usage: claim-photo.sh <photo-key> <slug>
#   photo-key: unsplash "photo-1554068865-24cecd4e34b8" or pexels "pexels-1444441"
# Prints OK if the photo is free (or already yours) and records it as yours; prints TAKEN-by-<slug> and exits 1 otherwise.
# Every photo may be used by ONE website only, across all client pitches.
REG=/home/user/Shehryarpaki123/client-pitches/_shared/photo-registry.txt
exec 9>>"$REG.lock"; flock 9
owner=$(awk -v k="$1" '$1==k{print $2; exit}' "$REG")
if [ -z "$owner" ]; then echo "$1 $2" >> "$REG"; echo OK; exit 0; fi
if [ "$owner" = "$2" ]; then echo OK; exit 0; fi
echo "TAKEN-by-$owner"; exit 1
