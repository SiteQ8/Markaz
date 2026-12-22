/* Reads index.html as it was built and checks the search without a browser:
 * a word is found whichever way its Arabic letters are typed, and every
 * control answers to its own number.
 *
 * Usage: node scripts/check_page.mjs
 */
import { readFileSync } from 'node:fs';

const page = readFileSync(new URL('../index.html', import.meta.url), 'utf8');
const line = (start) => page.split('\n').find((x) => x.startsWith(start));
const fold = new Function(line('const fold=') + 'return fold;')();
const { controls } = JSON.parse(line('const C = ').slice('const C = '.length).replace(/;\s*$/, ''));

const text = (c) => fold([c.id, c.t, c.tAr, c.r, c.rAr, ...(c.ck || []), ...(c.ckAr || [])].join(' '));
const found = (q) => controls.filter((c) => text(c).includes(fold(q))).map((c) => c.id).join(' ');
const faults = [];

for (const [a, b] of [['إدارة الثغرات', 'ادارة الثغرات'], ['المصادقة', 'المصادقه'], ['الاحتياطي', 'الاحتياطى'], ['أمن', 'امن']]) {
  if (!found(a)) faults.push(`${a}: nothing found`);
  if (found(a) !== found(b)) faults.push(`${a} and ${b} do not find the same controls`);
}
for (const c of controls) if (!found(c.id).split(' ').includes(c.id)) faults.push(`${c.id}: not found by its number`);
if (fold('إدارة') === 'إدارة' || fold('أمن السحابة').length !== 'أمن السحابة'.length) faults.push('fold changes the length of a text or leaves the hamza');

if (faults.length) { console.error(faults.join('\n')); process.exit(1); }
console.log(`search: ${controls.length} controls, each found by its number, Arabic spellings alike`);
