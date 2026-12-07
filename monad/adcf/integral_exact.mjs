// Exact enumeration, not empirical or simulated human data. Node >=18.
import assert from 'node:assert/strict';
const rows = [0,1].flatMap(a => [0,1].map(b => ({a,b,y:a^b,control:a})));
function accuracy(target, features) {
  const groups = new Map();
  for (const row of rows) {
    const key = JSON.stringify(features.map(k => row[k]));
    const counts = groups.get(key) ?? [0,0];
    counts[row[target]]++;
    groups.set(key, counts);
  }
  return [...groups.values()].reduce((sum,c) => sum + Math.max(...c),0)/rows.length;
}
const results = Object.fromEntries(['y','control'].map(t => [t, Object.fromEntries([['A',['a']],['B',['b']],['AB',['a','b']]].map(([k,f])=>[k,accuracy(t,f)]))]));
assert.deepEqual(results,{y:{A:0.5,B:0.5,AB:1},control:{A:1,B:0.5,AB:1}});
console.log(JSON.stringify({classification:'exact enumeration; not human data',results},null,2));
