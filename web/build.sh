#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
watch=${WATCH_JSON:-$work/watch.json}
tagged=${TAGGED_JSON:-$work/tagged.json}
if [ -z "${WATCH_JSON:-}" ]; then
  curl -fsS --max-time 20 https://blood-watch.kit-langton.workers.dev/data/latest.json -o "$watch"
fi
if [ -z "${TAGGED_JSON:-}" ]; then
  gh api --paginate --slurp -X GET search/repositories \
    -f 'q=topic:awesome-blood-list is:public archived:false fork:false' -F per_page=100 > "$tagged"
fi
blood run web/build.blood -- "$watch" "$tagged" > "$work/directory.json"
mkdir -p dist
cp web/index.html web/directory.css web/directory.js web/blood-watch-MIT.txt assets/logo.svg assets/social-preview.png dist/
cp LICENSE dist/LICENSE.txt
cp "$work/directory.json" dist/
if [ -n "${SITE_URL:-}" ]; then
  sed "s|content=\"social-preview.png\"|content=\"${SITE_URL%/}/social-preview.png\"|" web/index.html > dist/index.html
fi
