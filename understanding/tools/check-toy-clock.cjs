// Exhaust the small model. Run with node understanding/tools/check-toy-clock.cjs.
// Only the pure arithmetic section runs here. The display remains in the browser.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const html = fs.readFileSync(path.join(__dirname, '../model/toy-clock/index.html'), 'utf8');
const src = html.split('<script id="math">')[1].split('</script>')[0];
const toy = Function(src + '\nreturn {read, fit, sq, orbits, home, maxDepth}')();

// Separate reference implementation. Use coefficient arrays and convolution.
// To read a shadow, search for a multiple that cancels all the high coefficients.
function coefficients(n) {
  return Array.from(n.toString(2), Number).reverse();
}
function pack(a) {
  return a.reduce((sum, v, i) => sum + (v % 2) * 2 ** i, 0);
}
function product(a,b) {
  const x = coefficients(a), y = coefficients(b);
  const z = Array(x.length+y.length-1).fill(0);
  x.forEach((u,i)=> y.forEach((v,j)=> { z[i+j] += u*v; }));
  return pack(z);
}
function remainders(n,divisor) {
  const cap = 2 ** (coefficients(divisor).length-1);
  const possible = [];
  for (let quotient=0; quotient<Math.max(1,n+1); quotient++) {
    const rem = n ^ product(divisor,quotient);
    if (rem<cap) possible.push(rem);
  }
  assert.equal(possible.length,1);
  return possible[0];
}
const points = Array.from({length:16},(_,n)=>n);
assert.deepEqual(toy.orbits.map(o=>o.p), [2,3,7,19,25,31]);
assert.deepEqual(toy.orbits.flatMap(o=>o.loop).sort((a,b)=>a-b), points);
let tests=0;
for(const {p,loop} of toy.orbits) {
  const d=coefficients(p).length-1;
  assert.equal(loop.length,d);
  // No nonconstant proper factor, including reducible trial divisors.
  for(let trial=2;trial<2**d;trial++) assert.notEqual(remainders(p,trial),0);
  for(const x of points) {
    const squared=remainders(product(x,x),19);
    assert.equal(toy.sq(x),squared);
    const value=coefficients(p).reverse().reduce((v,b)=>remainders(product(v,x),19)^b,0);
    assert.equal(value===0,loop.includes(x));
    if(loop.includes(x))assert.equal(squared,loop[(loop.indexOf(x)+1)%d]);
  }
  const last=4/d;
  assert.equal(toy.maxDepth(p),last);
  let divisor=1;
  for(let k=1;k<=last;k++) {
    divisor=product(divisor,p);
    const expected=points.map(x=>remainders(x,divisor));
    for(const x of points) {
      assert.equal(toy.read(x,p,k),expected[x]);
      const candidates=points.filter(y=>expected[x]===expected[y]);
      assert.deepEqual(toy.fit(x,p,k),candidates);
      assert.equal(candidates.length,2**(4-k*d));
      tests++;
    }
  }
  for(const f of points) {
    const taller=f^divisor;
    assert.ok(taller>=16&&taller<32);
    assert.equal(toy.read(taller,p,last),toy.read(f,p,last));
    assert.notEqual(toy.read(taller,p,last+1),toy.read(f,p,last+1));
  }
}
for (const [t,n] of [16,2,4,2,16].entries()) {
  let current=[...points];
  for(let i=0;i<t;i++) current=current.map(a=>remainders(product(a,a),19));
  assert.equal(current.filter((a,j)=>a===j).length,n);
  assert.equal(toy.home(t),n);
}
assert.equal(tests,208);
console.log(tests,'object/lens/depth cases, 96 taller alternatives, six orbits and all five clock settings passed.');
