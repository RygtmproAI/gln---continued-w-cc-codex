// Test the wave solver that sits inside index.html.   node live.js        (about ten seconds)
// It is run exactly as written in the page, with a sharper click than the page uses, and its
// echoes are compared with arithmetic: echo c at time 2 ln c, as loud as the share of the
// numbers from 1 to c that have no factor in common with c.
const fs = require('fs'), vm = require('vm'), path = require('path');
const page = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
const code = page.slice(page.indexOf('/* solver:start */'), page.indexOf('/* solver:end */'));
const box = { Math, Float64Array, Int32Array }; vm.createContext(box);
vm.runInContext(code + '\nthis.api = { buildShape, sendClick, step, mouth };', box);
const { buildShape, sendClick, step, mouth } = box.api;
const gcd = (a, b) => b ? gcd(b, a % b) : a, share = c => { let n = 0; for (let a = 1; a <= c; a++) if (gcd(a, c) === 1) n++; return n / c; };
let bad = 0;
for (const [name, kappa, kmax, kcut, upTo] of [['the click the page uses', 14, 38, 29, 5], ['a sharper click', 26, 76, 58, 9]]) {
  const S = buildShape(60, kmax, kcut), out = []; sendClick(S, kappa);
  while (S.t < S.first + 2 * Math.log(upTo) + 0.1) { step(S); out.push([S.t - S.first, mouth(S)]); }
  let late = 0, off = 0;
  for (let c = 1; c <= upTo; c++) {
    const w = 2 * Math.log(c), near = out.filter(p => Math.abs(p[0] - w) < 0.04).reduce((a, b) => b[1] > a[1] ? b : a);
    late = Math.max(late, Math.abs(near[0] - w)); off = Math.max(off, Math.abs(near[1] - share(c)));
  }
  const ok = late < 0.01 && off < 0.03; bad += !ok;
  console.log(`${ok ? 'ok   ' : 'FAIL '} ${name}, ${S.size} points: echoes 1 to ${upTo} on time within ${late.toFixed(3)}, loudness within ${off.toFixed(3)}`);
}
process.exit(bad ? 1 : 0);
