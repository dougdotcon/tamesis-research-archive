// ADCF synthetic benchmark: no human data, no empirical claims.
function run(seed,mode){
 let s=seed>>>0; function rng(){s=(Math.imul(1664525,s)+1013904223)>>>0;return s/4294967296}
 function sample(domain){const a=rng()*2-1,b=rng()*2-1,noise=(rng()-.5)*.5;return {x:domain?[b,a]:[a,b],domain,y:a+b*.35+noise>0?1:0,affect:rng()}}
 const train=Array.from({length:240},(_,i)=>sample(i%2));
 const test=Array.from({length:1000},()=>sample(1));
 const aligned=mode!=="surface";
 const features=e=>aligned&&e.domain?[e.x[1],e.x[0],1]:[...e.x,1];
 const w=[0,0,0];
 function update(e,y=e.y){const x=features(e),p=1/(1+Math.exp(-w.reduce((v,k,j)=>v+k*x[j],0)));for(let j=0;j<w.length;j++)w[j]+=.06*(y-p)*x[j]}
 for(const e of train)update(e);
 for(let k=0;k<240;k++){
   const e=mode==="weighted"?(function(){let chosen=train[0];for(let j=0;j<10000;j++){chosen=train[Math.floor(rng()*train.length)];if(rng()<.2+.8*chosen.affect)return chosen}return chosen})():train[Math.floor(rng()*train.length)];
   update(e,mode==="shuffled"?train[Math.floor(rng()*train.length)].y:e.y);
 }
 return test.reduce((n,e)=>n+Number(Number(w.reduce((v,k,j)=>v+k*features(e)[j],0)>=0)===e.y),0)/test.length;
}
function benchmark(){const modes=["uniform","weighted","shuffled","surface"];const seeds=Array.from({length:30},(_,i)=>i+1);const scores=Object.fromEntries(modes.map(m=>[m,seeds.map(s=>run(s,m))]));const mean=a=>a.reduce((x,y)=>x+y,0)/a.length;const summary=Object.fromEntries(modes.map(m=>[m,mean(scores[m])]));const paired=scores.weighted.map((v,i)=>v-scores.uniform[i]);return {seeds,modes,summary,weighted_minus_uniform:mean(paired),paired, scores}}
const result=benchmark();
if(run(1,"uniform")!==run(1,"uniform")||Object.values(result.summary).some(x=>x<0||x>1)||result.paired.length!==30)throw Error("smoke check failed");
console.log(JSON.stringify(result,null,2));
