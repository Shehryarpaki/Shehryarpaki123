#!/bin/bash
# Usage: check-photos.sh <slug>  -> lists every photo in <slug>/index.html that is not claimed by <slug> (must print nothing)
D=/home/user/Shehryarpaki123/client-pitches; REG=$D/_shared/photo-registry.txt
grep -oE 'images\.unsplash\.com/photo-[0-9]+-[0-9a-f]+|images\.pexels\.com/photos/[0-9]+' "$D/$1/index.html" | sed -E 's#images\.unsplash\.com/##; s#images\.pexels\.com/photos/#pexels-#' | sort -u | while read k; do
  o=$(awk -v k="$k" '$1==k{print $2; exit}' "$REG"); [ "$o" = "$1" ] || echo "NOT YOURS: $k (owner: ${o:-unclaimed})"; done
