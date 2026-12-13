#!/usr/bin/env node
// SPDX-License-Identifier: CC-BY-NC-4.0
// Erzeugt Anhang A (Vorlagenübersicht) aus js/library.js und schreibt ihn zwischen die Markierungen
// ANHANG-A-BEGIN / ANHANG-A-END in docs/lehrerhandreichung.md.
// Aufruf (im Repo-Wurzelordner):  node docs/design/erzeuge-anhang-a.js
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '../..');
const L = new Function(fs.readFileSync(path.join(root, 'js/library.js'), 'utf8') + ';return PlotoriaLibrary;')();
const esc = s => String(s).replace(/\|/g, '\\|');
const groups = {};
for (const t of L.TEMPLATES) (groups[t.grade] = groups[t.grade] || []).push(t);
let out = 'Alle Vorlagen der Aufgabenbibliothek (Plotoria 3.1), nach Jahrgangsstufe und Lernbereich. „Lösung“ bedeutet: Die Vorlage enthält einen als Lösung verborgenen Graphen (Taste `L`). Suche und Stufenfilter stehen oben im Vorlagen-Fenster.\n\n';
const gr = L.GRADES.map(g => g.id);
for (const g of [8, 9, 10, 11, 12, 13, 0]) {
  const list = groups[g] || [];
  out += `### ${g === 0 ? 'Allgemein' : 'Jahrgangsstufe ' + g} (${list.length} Vorlagen)\n\n| Vorlage | Lernbereich | Inhalt | Lösung |\n|---|---|---|---|\n`;
  for (const t of list) out += `| **${esc(t.title)}** | ${esc(t.topic)} | ${esc(t.text)} | ${(t.fns || []).some(f => f.sol) ? '✓' : ''} |\n`;
  out += '\n';
}
const total = L.TEMPLATES.length;
out += `*Insgesamt ${total} Vorlagen.*\n`;
const f = path.join(root, 'docs/lehrerhandreichung.md');
let md = fs.readFileSync(f, 'utf8');
const re = /(<!-- ANHANG-A-BEGIN -->)[\s\S]*?(<!-- ANHANG-A-END -->)/;
if (!re.test(md)) throw new Error('Markierungen fehlen');
fs.writeFileSync(f, md.replace(re, (m, a, b) => a + '\n' + out + b));
console.log('Anhang A:', total, 'Vorlagen');
