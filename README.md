# csv-dedupe-sprint

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/theyschool/csv-dedupe-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/theyschool/csv-dedupe-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty "Fastest CSV Dedupe Sprint in Node":
a short Node program `main.mjs` that reads `/input/<id>.in` and writes the
deduplicated CSV to `/output/<id>.out` — header printed once unchanged,
exact duplicate data rows removed keeping the first occurrence in original
order, rows compared as whole lines, a single trailing empty line ignored,
and every output line ending in a newline. One pass, one `Set`, one join:
no dependencies, no per-row parsing.

`main.py` is the entrypoint; it writes the program text to
`/output/entry.txt` for the make.fun judge.
