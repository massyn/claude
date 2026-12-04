#!/usr/bin/env bash
# Deterministic checks for output from the writer skill. No judgement needed.
# Usage: checks.sh [--blog] <file>...
# Exit status is the number of files that failed.
set -u

blog=0
if [ "${1:-}" = "--blog" ]; then blog=1; shift; fi

categories="security aws cloud coding ai devops motorcycle movies electronics opinion massyn.net misc"
emdash=$(printf '\xe2\x80\x94')
arrows=$(printf '\xe2\x86\x92\\|\xe2\x86\x90\\|\xe2\x87\x92')
us_words='\b(color|colors|behavior|behaviors|organization|organizations|organize|organized|analyze|analyzed|center|favorite|honor|neighbor|catalog|optimize|recognize|customize|standardize|utilize)\b'
failed=0

for f in "$@"; do
  problems=()

  grep -q "$emdash" "$f" && problems+=("contains an em dash")
  grep -q '\[CHECK' "$f" && problems+=("contains a [CHECK] marker")
  grep -q "$arrows" "$f" && problems+=("contains an arrow symbol")
  grep -qiP "$us_words" "$f" && problems+=("contains a US spelling")
  grep -qiP '\b(delve|tapestry|seamless|game-changer|cutting-edge|ever-evolving|it.s important to note)\b' "$f" && problems+=("contains an AI tell")
  grep -qP '\r$' "$f" && problems+=("has CRLF line endings")

  if [ "$blog" = 1 ]; then
    cat=$(sed -n '/^categories:/,/^[a-z]*:/p' "$f" | grep -E '^\s+- ' | head -1 | sed 's/^\s*- //')
    n=$(sed -n '/^categories:/,/^[a-z]*:/p' "$f" | grep -cE '^\s+- ')
    [ "$n" = 1 ] || problems+=("must have exactly one category, has $n")
    case " $categories " in *" $cat "*) ;; *) problems+=("category '$cat' is not in the allowed list") ;; esac
    while read -r t; do
      case "$t" in *[A-Z]*|*" "*) problems+=("tag '$t' must be lowercase and hyphenated") ;; esac
      [ "$t" = "$cat" ] && problems+=("tag '$t' repeats the category")
    done < <(sed -n '/^tags:/,/^[a-z]*:/p' "$f" | grep -E '^\s+- ' | sed 's/^\s*- //')
    title=$(grep -m1 '^title:' "$f" | sed 's/^title:\s*//')
    slug=$(printf '%s' "$title" | tr 'A-Z' 'a-z' | sed 's/[^a-z0-9]\+/-/g; s/^-//; s/-$//')
    [ "$(basename "$f" .md)" = "$slug" ] || problems+=("filename does not match title slug '$slug'")
  fi

  if [ ${#problems[@]} -gt 0 ]; then
    failed=$((failed + 1))
    echo "FAIL $f"
    for p in "${problems[@]}"; do echo "  - $p"; done
  else
    echo "PASS $f"
  fi
done

exit "$failed"
