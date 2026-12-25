---
name: visual-explainer
description: Use whenever the person asks for a visual representation, to show or explain something visually, or a picture of a part or steps, e.g. "show me how this shelf hangs". Picks the clearest kind first (flat drawing, 3D step pictures, moving drawing or anatomy), then makes one web page. Not for data charts.
---

# Visual explainer

Makes one page that explains a thing with pictures. First choose the kind of picture, because 3D is not always the clearest.

## Choose first

Ask: **what must the person see to get the answer?** Take the first row that fits.

| They must see | Make | Example |
|---|---|---|
| Nothing, a sentence does it | the sentence | "Left is loose" |
| The exact real part, and a good photo exists | a link to the photo | a car part number |
| Numbers | a chart | cost per month |
| Who talks to whom, an order of events, a system | flat boxes and labelled arrows | how a web page loads |
| Parts moving together inside a machine | a flat cut-through that moves, with play and a slider | how a lock opens |
| The same, but the person asks for a detailed or 3D interactive machine | the anatomy skill if it is installed; it costs far more, so say so first | an engine they can take apart |
| An outline or a direction, clear from straight above, in front or the side | a flat drawing from that side | Torx or hex, valve handle along or across |
| Something small or hidden: in a wall, in a hole, or where a hook, thread or slot grips | a flat cut-through or side view per step | a wall plug in brick, hook plates on a bed |
| Large, simple parts that go together, with the place where they meet visible from outside | **the 3D kit below** | hanging a shelf on a cleat |
| The same object in two or more states or steps | **the 3D kit below**, one picture per state | pipe bend with and without water |

For a flat drawing, write the SVG yourself and skip the kit. Keep to this: one picture per state or step, side by side, all visible without a click. Real colours and materials. Only the telling part in a strong colour. Zoom in until the telling part is large, even when the rest falls outside the picture. No arrow or label on top of the telling part. Every arrow points the way the thing really moves. Then do steps 1, 2, 5 and 6 below.

This table comes from blind comparisons, see `docs/when-to-use.md` in the repository.

## The 3D kit

The drawing code is already written, at the bottom of this file. You write only a short scene: about 1,000 to 3,000 characters for a whole page. Never write SVG paths for it by hand and never retype the kit.

## Steps

1. **Check the facts.** Look up what the real part looks like and what it gets confused with. Similar names often mean different parts. If you only found text and no photo, say so in `note`.
2. **Choose the telling part.** The one thing the person must spot. It is the only thing in `accent`. The page title says it in plain words ("Look for a bar across a slot").
3. **Write `scene.js`** (see below). For "which one is it": one picture per option, look-alikes included. Put `yes:1` only on the one right answer; leave it out when every picture is just a state or a step. For "how do I": one picture per action, showing the parts together, with one arrow for the movement.
4. **Build.** `SKILL` is the folder this file was loaded from:

```bash
{ echo '<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TITLE</title><meta name="claude:search" content="ONE OR TWO SENTENCES ON WHAT THE PAGE SHOWS"><body><script>'
  awk '/^\/\/ KIT START/{f=1} f; /^\/\/ KIT END/{f=0}' "$SKILL/SKILL.md"; cat scene.js; echo '</script></body></html>'; } > page.html
```

5. **Look at it once.** Screenshot at 1200 wide in light and 375 wide in dark. Check: is the telling part fully visible? Does anything float, or cut through something else? Can you tell the pictures apart with the words covered? Fix the scene, not the kit. One or two rounds are enough.
6. **Publish** page.html as a private artifact and send the link with one sentence that gives the answer. No artifacts here? Give the person the file.

No shell? Then copy the kit into the page yourself. That costs about 4,000 extra tokens, so first check whether words or a photo would do.

## Scene

World axes: **x** runs right and toward the viewer, **y** runs right and away, **z** is up. You see the top, the front (low y) and the right end (high x). Lay long things along x. Put the telling part on top, in front or at the high x end. Units are free, about 100 to 150 across.

| Call | Makes |
|---|---|
| `box(x0,x1,y0,y1,z0,z1,mat,holes)` | block |
| `rod(axis,u,v,r,from,to,mat,holes)` | round bar, pipe, disc. The centre u,v is x,y for axis z, x,z for y, y,z for x |
| `prism(outline,axis,from,to,mat,holes)` | any outline pushed along an axis, same u,v |
| `rounded(u,v,w,h,r)`, `circle(u,v,r)`, `arc(u,v,r,fromDeg,toDeg)` | outlines and curves |
| `sheet(points,thickness)` | outline of a bent strip: hook, bracket, clip |
| `move(items,x,y,z)`, `turn(items,axis,deg,at)` | moved or turned copy |
| `arrow(p1,p2)`, `tag(p,'A')` | movement arrow, letter badge. Always drawn on top |

- `mat`: `metal`, `dark`, `white`, `glass`, `wood`, `wall`, `accent`.
- `holes`: `[{o:outline, inside:[items], depth}]`. It goes through unless you give `depth`. Things in a hole go in `inside`. Split anything that also sticks out.
- Solids may touch but not overlap. Order is worked out for you. For tilted parts that are close together, list the far one first.
- To show the inside of something, draw it cut open: leave out the half nearest the viewer.
- `cam:{az,el}`: default 48 and 36. Raise `el` to 45 to 50 to look into a slot. Raise it to 75 when an outline on top is what counts, because a tilted view squashes it. Raise `az` to see long things more from the side.
- Pictures in one section share angle and scale. Start a new section when the size changes a lot.
- Captions: a bold verdict or action of at most 5 words, then one short line. No other text in the picture.

Example, a whole scene:

```js
const pipe=[rod('x',0,0,9,-70,-22,'metal'),box(-22,22,-15,15,-15,15,'metal'),rod('x',0,0,9,22,70,'metal'),rod('z',0,0,5,15,24,'metal')];
const lever=turn([box(-7,62,-6,6,24,28,'accent')],'z',0);
page({title:'Is the water on or off?',lead:'Look at the <b>handle</b> on the ball valve.',sections:[{h:'Compare the handle with the pipe',cam:{az:55,el:36},figs:[
{h:'In line: water runs',p:'Handle points along the pipe.',items:[pipe,lever]},
{h:'Across: water is off',p:'Handle stands square to the pipe.',items:[pipe,turn(lever,'z',-90)],yes:1},
{h:'Halfway: not closed',p:'Keep turning until it stops.',items:[pipe,turn(lever,'z',-45)]}]}]});
```

## Kit

Do not read or change this. The build command copies it.

```js
// KIT START
// World: x runs right and toward the viewer, y runs right and away, z is up. Seen faces: top (+z), front (-y), end (+x).
const circle=(u,v,r,n=32)=>Array.from({length:n},(_,i)=>[u+r*Math.cos(i/n*2*Math.PI),v+r*Math.sin(i/n*2*Math.PI)]);
const rounded=(u,v,w,h,r)=>[[u+w-r,v+r,-90],[u+w-r,v+h-r,0],[u+r,v+h-r,90],[u+r,v+r,180]].flatMap(([a,b,s])=>[0,1,2,3,4,5,6].map(i=>{const t=(s+i*15)*Math.PI/180;return[a+r*Math.cos(t),b+r*Math.sin(t)]}));
const arc=(u,v,r,from,to,n=16)=>Array.from({length:n+1},(_,i)=>{const t=(from+(to-from)*i/n)*Math.PI/180;return[u+r*Math.cos(t),v+r*Math.sin(t)]});
// Bent sheet: a centre line with a thickness, as an outline for prism().
const sheet=(pts,t)=>{const o=pts.map((p,i)=>{const a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1]);return[-(b[1]-a[1])/l*t/2,(b[0]-a[0])/l*t/2]});return[...pts.map((p,i)=>[p[0]+o[i][0],p[1]+o[i][1]]),...pts.map((p,i)=>[p[0]-o[i][0],p[1]-o[i][1]]).reverse()]};
// Solids. outline is [u,v] pairs: axis z takes [x,y], axis y takes [x,z], axis x takes [y,z].
const prism=(outline,axis,from,to,mat,holes=[])=>[{o:outline,axis,from,to,mat,holes,T:p=>p}];
const box=(x0,x1,y0,y1,z0,z1,mat,holes)=>prism([[x0,y0],[x1,y0],[x1,y1],[x0,y1]],'z',z0,z1,mat,holes);
const rod=(axis,u,v,r,from,to,mat,holes)=>prism(circle(u,v,r),axis,from,to,mat,holes);
const arrow=(...pts)=>[{arrow:pts,T:p=>p}];
const tag=(p,text)=>[{tag:text,at:p,T:p=>p}];
const place=(items,f)=>items.flat(9).map(i=>({...i,T:p=>f(i.T(p)),holes:i.holes?.map(h=>({...h,inside:h.inside&&place(h.inside,f)}))}));
const move=(items,x,y,z)=>place(items,p=>[p[0]+x,p[1]+y,p[2]+z]);
const turn=(items,axis,deg,at=[0,0,0])=>{const a={x:[1,2],y:[2,0],z:[0,1]}[axis],c=Math.cos(deg*Math.PI/180),s=Math.sin(deg*Math.PI/180);return place(items,p=>{const q=[...p],u=p[a[0]]-at[a[0]],v=p[a[1]]-at[a[1]];q[a[0]]=at[a[0]]+u*c-v*s;q[a[1]]=at[a[1]]+u*s+v*c;return q})};

const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],unit=a=>{const l=Math.hypot(...a)||1;return a.map(v=>v/l)},LIGHT=unit([.2,-.5,.95]);
const put=(i,[u,v],t)=>i.T(i.axis=='z'?[u,v,t]:i.axis=='y'?[u,t,v]:[t,u,v]);
const ptsOf=i=>i.arrow?i.arrow.map(i.T):i.tag?[i.T(i.at)]:i.o.flatMap(p=>[put(i,p,i.from),put(i,p,i.to)]);
let uid=0;
function draw(items,label,cam={},fitItems=items){
 const W=cam.w||400,H=cam.h||300,a=(cam.az??48)*Math.PI/180,e=(cam.el??36)*Math.PI/180;
 const V=[Math.cos(a)*Math.cos(e),-Math.sin(a)*Math.cos(e),Math.sin(e)],R=[Math.sin(a),Math.cos(a),0],U=[-Math.cos(a)*Math.sin(e),Math.sin(a)*Math.sin(e),Math.cos(e)];
 const raw=p=>[dot(p,R),-dot(p,U)],span=l=>[Math.min(...l),Math.max(...l)];
 items=items.flat(9);const f=fitItems.flat(9).flatMap(ptsOf).map(raw),[x0,x1]=span(f.map(p=>p[0])),[y0,y1]=span(f.map(p=>p[1])),k=Math.min((W-48)/(x1-x0),(H-48)/(y1-y0));
 const S=p=>{const q=raw(p);return[W/2+(q[0]-(x0+x1)/2)*k,H/2+(q[1]-(y0+y1)/2)*k]},d=(l,z=1)=>'M'+l.map(p=>S(p).map(v=>v.toFixed(1)).join(' ')).join('L')+(z?'Z':'');
 const fill=(m,n,g=1)=>`color-mix(in srgb,var(--${m}-a) ${Math.round((.1+.9*Math.max(0,dot(n,LIGHT)))*g*100)}%,var(--${m}-b))`;
 const face=(pts,c)=>`<path d="${d(pts)}" style="fill:${c};stroke:${c}"/>`;
 // Side faces of an outline: s=1 faces outward, s=-1 inward (walls of a hole).
 const sides=(i,o,from,to,s)=>{let A=0;o.forEach((p,j)=>{const q=o[(j+1)%o.length];A+=p[0]*q[1]-q[0]*p[1]});const w=Math.sign(A)*s;
  const N=o.map((p,j)=>{const q=o[(j+1)%o.length],b=put(i,p,from),c=put(i,[p[0]+(q[1]-p[1])*w,p[1]-(q[0]-p[0])*w],from);return unit(c.map((v,m)=>v-b[m]))});
  return o.map((p,j)=>{const q=o[(j+1)%o.length],l=[put(i,p,from),put(i,q,from),put(i,q,to),put(i,p,to)],n=N[j],hard=m=>dot(n,m)<.86||dot(m,V)<=.001;
   return{n,l,z:l.reduce((t,v)=>t+dot(v,V),0),e:d([l[0],l[1]],0)+d([l[2],l[3]],0)+(hard(N[(j||o.length)-1])?d([l[3],l[0]],0):'')+(hard(N[(j+1)%o.length])?d([l[1],l[2]],0):'')}}).filter(x=>dot(x.n,V)>.001).sort((p,q)=>p.z-q.z)};
 const solid=i=>{let s=sides(i,i.o,i.from,i.to,1).map(x=>face(x.l,fill(i.mat,x.n))+`<path class="e" d="${x.e}"/>`).join('');
  for(const[t,b]of[[i.from,i.to],[i.to,i.from]]){const p=put(i,i.o[0],t),q=put(i,i.o[0],b),n=unit(p.map((v,m)=>v-q[m]));if(dot(n,V)<=.001)continue;
   const cap=i.o.map(p=>put(i,p,t));s+=face(cap,fill(i.mat,n))+`<path class="e" d="${d(cap)}"/>`;
   for(const h of i.holes||[]){const id='h'+ ++uid,rim=d(h.o.map(p=>put(i,p,t))),end=h.depth?t+Math.sign(b-t)*h.depth:b;
    s+=`<clipPath id="${id}"><path d="${rim}"/></clipPath><g clip-path="url(#${id})"><path class="void" d="${rim}"/>${sides(i,h.o,t,end,-1).map(x=>face(x.l,fill(i.mat,x.n,.6))).join('')}${h.inside?sorted(h.inside.flat(9)).map(solid).join(''):''}</g><path class="e" d="${rim}"/>`}}
  return s};
 // Painter's order from bounding boxes; tilted parts that overlap keep the order they were listed in.
 const sorted=l=>{const B=l.map(i=>{const p=ptsOf(i);return[0,1,2].map(m=>span(p.map(q=>q[m]))).concat([0,1].map(m=>span(p.map(q=>S(q)[m]))))}),E=.01;
  const front=(p,q)=>p[0][0]>=q[0][1]-E||p[1][1]<=q[1][0]+E||p[2][0]>=q[2][1]-E,meet=(p,q)=>[3,4].every(m=>p[m][0]<q[m][1]&&q[m][0]<p[m][1]);
  const over=(i,j)=>{if(!meet(B[i],B[j]))return 0;const f=front(B[i],B[j]),g=front(B[j],B[i]);return f==g?(f?0:i>j):f};
  const left=l.map((_,i)=>i),out=[];while(left.length){const n=Math.max(0,left.findIndex(i=>left.every(j=>j==i||!over(i,j))));out.push(l[left.splice(n,1)[0]])}return out};
 const solids=items.filter(i=>i.o),floor=Math.min(...solids.flatMap(ptsOf).map(p=>p[2]))-.02*(x1-x0);
 const hull=l=>{const h=[];for(const s of[1,-1]){const c=[];for(const p of[...l].sort((a,b)=>s*(a[0]-b[0]||a[1]-b[1]))){while(c.length>1&&(c.at(-1)[0]-c.at(-2)[0])*(p[1]-c.at(-2)[1])<=(c.at(-1)[1]-c.at(-2)[1])*(p[0]-c.at(-2)[0]))c.pop();c.push(p)}h.push(...c.slice(0,-1))}return h};
 const shade='<g class="sh">'+solids.map(i=>`<path d="${d(hull(ptsOf(i)).map(p=>[p[0],p[1],floor]))}"/>`).join('')+'</g>';
 const marks=items.map(i=>{if(i.arrow){const p=i.arrow.map(i.T),q=p.map(S),[m,n]=q.slice(-2),t=Math.atan2(n[1]-m[1],n[0]-m[0]);return`<path class="ar" d="${d(p,0)}"/><path class="ah" transform="translate(${n[0]+11*Math.cos(t)},${n[1]+11*Math.sin(t)}) rotate(${t*180/Math.PI})" d="M0 0L-15-9V9Z"/>`}
  if(i.tag){const[x,y]=S(i.T(i.at));return`<circle class="tg" cx="${x}" cy="${y}" r="13"/><text class="tt" x="${x}" y="${y+5.5}">${i.tag}</text>`}return''}).join('');
 return`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${label}">${shade}${sorted(solids).map(solid).join('')}${marks}</svg>`}
const CSS=`:root{color-scheme:light dark;--bg:light-dark(#fff,#0d0e0f);--ink:light-dark(#121314,#f3f4f5);--soft:light-dark(#565b61,#a8adb3);--panel:light-dark(#f0f1f2,#191b1d);--acc:light-dark(#c23f08,#ff8a57);--edge:light-dark(#15171999,#000000b0);--void:light-dark(#17191b,#050506);
--metal-a:light-dark(#f4f5f6,#d9dbde);--metal-b:light-dark(#6d7278,#43474c);--accent-a:light-dark(#ff7a45,#ff8a57);--accent-b:light-dark(#a92f00,#a83a0c);--dark-a:light-dark(#5b6066,#6a6f75);--dark-b:light-dark(#1d1f22,#191b1d);--white-a:#fff;--white-b:light-dark(#8b9096,#777c82);--glass-a:light-dark(#dfe7ec,#4a555e);--glass-b:light-dark(#9fb0bb,#1d2329);--wood-a:light-dark(#e9d3b4,#b89a74);--wood-b:light-dark(#8a6a45,#4d3a26);--wall-a:light-dark(#e4e1db,#8d8a85);--wall-b:light-dark(#8f8a82,#3a3835)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 Inter,system-ui,sans-serif}main{max-width:1160px;margin:auto;padding:28px 20px 56px}
svg{display:block;width:100%;height:auto;overflow:visible}svg path{stroke-width:.6;stroke-linejoin:round;stroke-linecap:round}.e{fill:none;stroke:var(--edge)}svg .e{stroke-width:.8}.void{fill:var(--void)}.sh{fill:light-dark(#0000001c,#00000060);filter:blur(6px)}svg .ar{fill:none;stroke:var(--ink);stroke-width:5}.ah{fill:var(--ink)}.tg{fill:var(--ink)}.tt{fill:var(--bg);font:700 15px system-ui;text-anchor:middle}
h1{font-size:clamp(30px,4.4vw,48px);line-height:1.08;margin:0 0 12px;letter-spacing:-.02em;text-wrap:balance}h2{font-size:27px;line-height:1.2;margin:48px 0 6px}h3{font-size:20px;line-height:1.25;margin:0 0 4px}p{margin:0 0 10px;max-width:66ch}.top{display:grid;grid-template-columns:1fr 1.2fr;gap:24px;align-items:center}.row{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:18px;margin-top:18px}figure{margin:0;background:var(--panel);border-radius:14px;overflow:hidden}figcaption{padding:2px 20px 12px}figcaption p,.note{color:var(--soft);font-size:16px}.yes{outline:3px solid var(--acc);outline-offset:-3px}.yes h3,b{color:var(--acc)}a{color:inherit}@media(max-width:760px){.top{grid-template-columns:1fr;gap:4px}}`;
// page({title, lead, hero, cam, sections:[{h, p, cam, figs:[{h, p, items, yes}]}], note}). Pictures in one section share angle and scale.
function page(o){const fig=(g,s)=>`<figure class="${g.yes?'yes':''}">${draw(g.items,g.h+'. '+g.p,s.cam,s.figs.map(x=>x.items))}<figcaption><h3>${g.h}</h3><p>${g.p}</p></figcaption></figure>`;
 document.body.innerHTML=`<style>${CSS}</style><main><div class="${o.hero?'top':''}"><div><h1>${o.title}</h1><p>${o.lead}</p></div>${o.hero?draw(o.hero,o.title,o.cam):''}</div>${o.sections.map(s=>`<h2>${s.h}</h2>${s.p?`<p>${s.p}</p>`:''}<div class="row">${s.figs.map(g=>fig(g,s)).join('')}</div>`).join('')}${o.note?`<p class="note" style="margin-top:32px">${o.note}</p>`:''}</main>`}
// KIT END
```
