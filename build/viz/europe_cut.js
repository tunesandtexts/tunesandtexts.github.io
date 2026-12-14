// Cuts assets/vendor/europe.json from world-atlas countries-50m (npm world-atlas@2.0.2, topojson-client@3.1.0). Run with node from a folder holding both packages.
const tc=require('topojson-client');const fs=require('fs');
const t=JSON.parse(fs.readFileSync('../world-atlas-2.0.2/package/countries-50m.json'));
const fc=tc.feature(t,t.objects.countries);
const B=[-11,34,40,71.5];
const r=x=>Math.round(x*50)/50;
function ringIn(ring){return ring.some(([x,y])=>x>B[0]&&x<B[2]&&y>B[1]&&y<B[3]);}
const out=[];
for(const f of fc.features){let g=f.geometry;if(!g)continue;
 let polys=g.type==='Polygon'?[g.coordinates]:g.coordinates;
 polys=polys.filter(p=>ringIn(p[0])).map(p=>p.map(ring=>{const o=[];let last=null;for(const [x,y] of ring){const q=[r(x),r(y)];if(!last||q[0]!==last[0]||q[1]!==last[1]){o.push(q);last=q;}}return o;}).filter(ring=>ring.length>3));
 polys=polys.filter(p=>p.length);
 if(polys.length) out.push({type:'Feature',properties:{name:f.properties.name},geometry:{type:'MultiPolygon',coordinates:polys}});}
fs.writeFileSync('europe.json',JSON.stringify({type:'FeatureCollection',features:out}));
console.log(out.length);
