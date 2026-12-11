#!/bin/bash

BASE="https://miquelsupermercat.com"
OUTPUT="miquel-images"

mkdir -p "$OUTPUT"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

echo "Fetching homepage..."

if ! curl -fLsS --connect-timeout 10 --max-time 30 \
    "$BASE/" -o "$TMP/home.html"; then
    echo "ERROR: Website unreachable. No images can be downloaded."
    exit 1
fi

python3 - "$TMP/home.html" "$BASE" > "$TMP/urls.txt" <<'PY'
from html.parser import HTMLParser
from urllib.parse import urljoin
import sys

class Parser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            for key in ("src", "data-src", "data-original"):
                if a.get(key):
                    print(urljoin(sys.argv[2], a[key]))
            for key in ("srcset", "data-srcset"):
                if a.get(key):
                    for item in a[key].split(","):
                        print(urljoin(sys.argv[2], item.strip().split()[0]))

p = Parser()
p.feed(open(sys.argv[1], encoding="utf-8").read())
PY

sort -u "$TMP/urls.txt" | while IFS= read -r url; do
    filename=$(printf '%s' "$url" | sha256sum | cut -c1-20)
    extension="${url%%\?*}"
    extension="${extension##*.}"

    case "$extension" in
        jpg|jpeg|png|webp|gif|svg) ;;
        *) extension="jpg" ;;
    esac

    echo "Downloading $url"

    curl -fLsS --connect-timeout 10 --max-time 30 \
        "$url" -o "$OUTPUT/$filename.$extension" || \
        echo "Failed: $url"
done

echo "Finished. Files saved in $OUTPUT/"
