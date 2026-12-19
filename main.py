import os

ENTRY = """import fs from 'node:fs';
// Single CSV in /input -> /output/<basename>.out.
const name = fs.readdirSync('/input')[0];
const lines = fs.readFileSync('/input/' + name, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // drop one trailing empty line
// Header once, unchanged; dedupe data rows only (a row equal to the
// header is kept), whole-line, first occurrence, original order.
const seen = new Set(), out = lines.slice(0, 1);
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  if (!seen.has(row)) { seen.add(row); out.push(row); }
}
// One pass, O(1) Set lookups, one join: fast on large inputs.
fs.mkdirSync('/output', { recursive: true });
fs.writeFileSync('/output/' + name.replace(/\\.in$/, '') + '.out',
  out.length ? out.join('\\n') + '\\n' : '');
"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
print(len(ENTRY))
