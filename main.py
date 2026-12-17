"""Write the entry text: a one-pass Node CSV dedupe program (main.mjs)."""
import os

ENTRY = """// main.mjs - fastest CSV dedupe: one pass, one Set, no parsing.
// Whole lines are the keys, so quoted commas need no special handling
// and exact duplicates hash-match in O(1). First occurrence wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

const id = process.argv[2]
  ?? readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop();      // ignore one trailing empty line

const seen = new Set();
const out = lines.length ? [lines[0]] : []; // header once, unchanged
for (let i = 1; i < lines.length; i++) {
  const before = seen.size;
  seen.add(lines[i]);                       // single lookup, no has()+add()
  if (seen.size > before) out.push(lines[i]);
}
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
