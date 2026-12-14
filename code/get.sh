#!/bin/bash
# get.sh URL [name]  -> raw/name(.pdf) and raw/name.txt
cd "$(dirname "$0")/../raw"; u="$1"; n="${2:-$(basename "${u%%\?*}")}"
curl -sL --compressed -m 120 -A 'Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0' -o "$n" -w "$n %{http_code} %{size_download}\n" "$u"
printf '%s\t%s\n' "$n" "$u" >> urls.tsv
if head -c5 "$n" | grep -q '%PDF'; then "/mnt/c/Program Files/Git/mingw64/bin/pdftotext.exe" -layout -enc UTF-8 "$n" "$n.txt" 2>/dev/null; wc -w "$n.txt"
else python3 -I ../code/h2t.py "$n" > "$n.txt"; wc -w "$n.txt"; fi
