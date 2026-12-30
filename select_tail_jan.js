const day=a=>a.slice(0,2);
const url=(r,a)=>{const sha=REPOS[r].sha[day(a)]; if(!sha) throw new Error(`Sem SHA para ${a} no repo ${r}`); return `${REPOS[r].jsd}@${sha}/${a}`;};
const alt=(r,a)=>`${REPOS[r].pages}/${a}`;
const p=Object.fromEntries(new Intl.DateTimeFormat("en-CA",{timeZone:"America/Sao_Paulo",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hour12:false}).formatToParts(new Date()).map(x=>[x.type,x.value]));
const today=`${p.day}/${p.month}/${p.year}`; const hour=parseInt(p.hour,10);
const slot=hour<11?"story":(hour<16?"feed":"reels");
const due=SCHEDULE.filter(x=>x.date===today&&x.slot===slot);
const out=[];
for(const post of due){
  const r=post.repo; const u=a=>url(r,a);
  const all=[...post.assets,...(post.cover?[post.cover]:[])];
  const altMap=Object.fromEntries(all.map(a=>[u(a),alt(r,a)]));
  if(post.type==="feed") out.push({json:{type:"feed",caption:post.caption,image_url:u(post.assets[0]),alt:altMap}});
  else if(post.type==="carousel") out.push({json:{type:"carousel",caption:post.caption,assetsUrls:post.assets.map(u),alt:altMap}});
  else if(post.type==="reel") out.push({json:{type:"reel",caption:post.caption,video_url:u(post.assets[0]),...(post.cover?{cover_url:u(post.cover)}:{}),alt:altMap}});
  else if(post.type==="story") out.push({json:{type:"story",frames:post.assets.map(a=>({url:u(a),field:a.toLowerCase().endsWith(".mp4")?"video_url":"image_url"})),alt:altMap}});
}
return out;
