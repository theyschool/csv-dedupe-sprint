import os

ENTRY = """import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// main.mjs: one-pass CSV dedupe; id from argv, else the /input/<id>.in file.
const id = process.argv[2]
  ?? readdirSync('/input').find((f) => f.endsWith('.in')).slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line

// Header enters the Set first: printed once, repeats dropped, order kept.
const seen = new Set();
const out = [];
for (const line of lines) {
  const row = line.endsWith('\\r') ? line.slice(0, -1) : line; // tolerate CRLF
  const before = seen.size;
  seen.add(row); // one lookup: size grows only for a first occurrence
  if (seen.size > before) out.push(row);
}
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
