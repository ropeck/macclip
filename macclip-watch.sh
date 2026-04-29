#!/bin/bash
LAST=""
while true; do
  NOW="$(pbpaste)"
  if [[ "$NOW" != "$LAST" && -n "$NOW" ]]; then
    LAST="$NOW"
    jq -n --arg text "$NOW" --arg source "$(hostname)" \
      '{text:$text, source:$source}' |
      curl -s \
        -H "Authorization: Bearer $CLIP_TOKEN" \
        -H "Content-Type: application/json" \
        --data @- \
        http://romeo.local:8765/clip >/dev/null
  fi
  sleep 0.5
done
