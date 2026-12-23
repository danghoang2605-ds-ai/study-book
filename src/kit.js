const kit=()=>{const[cx,cy,w,h]=V.view||[0,0,10,8],pad=W<500?.98:.94,U=Math.min(W*pad/w,H*pad/h),ox=W/2-cx*U,oy=H/2+cy*U;const p={U,W,H,X:x=>ox+x*U,Y:y=>oy-y*U,inv:(px,py)=>[(px-ox)/U,(oy-py)/U]};
 p.box=[...p.inv(0,H),...p.inv(W,0)];p.pt=a=>[p.X(a[0]),p.Y(a[1])];
 p.g=(o,s)=>o<=.004?'':`<g opacity="${Math.min(1,o)}">${s}</g>`;
 p.ln=(a,b,c,w=2,d='',o=1)=>(w=w>2.4?w*.6:w,`<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${c}" stroke-width="${w}" stroke-linecap="${d?'butt':'round'}" ${d&&`stroke-dasharray="${d}"`} opacity="${o}"/>`);
 p.line=(a,b,...r)=>p.ln(p.pt(a),p.pt(b),...r);
 p.arr=(a,b,c,w=5)=>{w*=.5;const l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(l<2)return`<circle cx="${b[0]}" cy="${b[1]}" r="${w*.8}" fill="${c}"/>`;const ux=(b[0]-a[0])/l,uy=(b[1]-a[1])/l,h=Math.min(7+w*1.9,l*.6),k=h*.36;return`<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]-ux*h*.85}" y2="${b[1]-uy*h*.85}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/><path d="M${b[0]} ${b[1]}L${b[0]-ux*h-uy*k} ${b[1]-uy*h+ux*k}L${b[0]-ux*h+uy*k} ${b[1]-uy*h-ux*k}Z" fill="${c}" stroke="${c}" stroke-width=".8" stroke-linejoin="round"/>`};
 p.arrow=(a,b,...r)=>p.arr(p.pt(a),p.pt(b),...r);
 p.pol=(q,f,o=1,s='none',w=2)=>`<polygon points="${q.join(' ')}" fill="${f}" fill-opacity="${o}" stroke="${s}" stroke-width="${w}" stroke-linejoin="round"/>`;p.poly=(q,...r)=>p.pol(q.map(p.pt),...r);
 p.dt=(a,c,r=6,s='none',w=2.5)=>`<circle cx="${a[0]}" cy="${a[1]}" r="${r*.78}" fill="${c}" stroke="${s}" stroke-width="${w}"/>`;p.dot=(a,...r)=>p.dt(p.pt(a),...r);
 p.lab=(q,t,o=1,dx=0,dy=0,cls='')=>{if(o>.02)labs.push([q[0]+dx,q[1]+dy,t,o,cls])};
 p.tip=(a,b,t,o=1,d=26)=>{const A=p.pt(a),B=p.pt(b),l=Math.hypot(B[0]-A[0],B[1]-A[1])||1;p.lab(B,t,o,(B[0]-A[0])/l*d,(B[1]-A[1])/l*d)};
 p.grid=(o=1)=>{let s='';const[x0,y0,x1,y1]=p.box;for(let x=Math.ceil(x0);x<=x1;x++)s+=p.line([x,y0],[x,y1],x?'var(--g1)':'var(--g2)',x?1:1.5);for(let y=Math.ceil(y0);y<=y1;y++)s+=p.line([x0,y],[x1,y],y?'var(--g1)':'var(--g2)',y?1:1.5);return p.g(o,s)};
 p.right=(at,u,v,c='var(--ink)')=>{const n=a=>{const l=Math.hypot(...a)||1;return a.map(x=>x/l)},s=.26,a=n(u).map(x=>x*s),b=n(v).map(x=>x*s),q=[[at[0]+a[0],at[1]+a[1]],[at[0]+a[0]+b[0],at[1]+a[1]+b[1]],[at[0]+b[0],at[1]+b[1]]];return`<polyline points="${q.map(p.pt).join(' ')}" fill="none" stroke="${c}" stroke-width="2"/>`};
 /* 3-D: floor coordinates (u along 1, w along x centered), n = height above the sheet */
 const K=Math.min(W/8.7,H/5.6),c=Math.cos(orb.y),s=Math.sin(orb.y),cp=Math.cos(orb.p),sp=Math.sin(orb.p);
 p.F=(u,w,n)=>{const a=u-2.5,x=a*c-w*s,z=a*s+w*c,d=14/(14+z*cp-n*sp);return[W/2+x*K*d,H*.6-(n*cp+z*sp)*K*d]};p.P=q=>p.F((q[0]+q[1]+q[2])/Math.sqrt(3),(q[2]-q[0])/Math.SQRT2,(2*q[1]-q[0]-q[2])/Math.sqrt(6));
 p.sheet=()=>{let r=p.pol([[-1,-2.5],[6,-2.5],[6,2.5],[-1,2.5]].map(q=>p.F(q[0],q[1],0)),'var(--sh)',.42,'var(--shl)',1.5);for(let u=0;u<6;u++)r+=p.ln(p.F(u,-2.5,0),p.F(u,2.5,0),'var(--shl)',1,'',.45);for(let w=-1.5;w<2;w++)r+=p.ln(p.F(-1,w,0),p.F(6,w,0),'var(--shl)',1,'',.45);return r};
 p.axes=(o,far)=>{let r='';[[1,0,0],[0,1,0],[0,0,1]].forEach((e,i)=>{const q=p.P(e.map(x=>x*(far&&i===2?3.6:2.3)));r+=p.ln(p.P([0,0,0]),q,'var(--soft)',1.3,'3 5');p.lab(q,'\\text{plant '+(i+1)+'}',o,i==2?34:0,[16,-12,20][i],'s')});return p.g(o,r)};
 p.oy=orb.y;p.op=orb.p;return p};
