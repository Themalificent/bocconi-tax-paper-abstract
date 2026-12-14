#!/bin/bash
# wiki.sh "Page title" out
u="https://en.wikipedia.org/w/index.php?title=$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1].replace(" ","_")))' "$1")&action=raw"
curl -s -m 60 -A 'research-notes/1.0 (academic use)' -o "raw/$2" -w "$2 %{http_code} %{size_download}\n" "$u"; printf '%s\t%s\n' "$2" "$u" >> raw/urls.tsv
