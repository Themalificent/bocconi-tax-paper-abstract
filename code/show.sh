#!/bin/bash
# show.sh pattern [maxlines] : compact text of raw/*pattern*.txt from ANSWER onward
for f in raw/*$1*.txt; do echo "#### $f"; sed 's/   */  /g' "$f" | grep -v '^\s*$' | awk '/ANSWER/{a=1} a' | cut -c1-230 | head -${2:-60}; done
