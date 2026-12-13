(()=>{
const CFG=window.CM_CONFIG||{};
const BOOKS={
 'the-tax-perspective':{name:'The Tax Perspective',short:'Tax Perspective',cover:'/img/ttp.webp',amazon:'https://www.amazon.com/dp/B0HVKPRMJW',
  about:'For readers of The Tax Perspective. Ask tax questions, get Manuel’s weekly tips and learn from other families and small business owners.',
  perks:['Ask Manuel your tax questions','Weekly tax tips and new rules','Talk with other readers'],
  rules:['Be kind and respectful','No personal tax IDs or account numbers','General guidance, not personal tax advice']},
 'your-past-is-a-lesson':{name:'Your Past Is a Lesson, Not a Life Sentence',short:'Your Past Is a Lesson',cover:'/img/ypl.webp',amazon:'https://www.amazon.com/dp/B0HTQSGSSM',
  about:'For readers of Your Past Is a Lesson. Share your progress, answer the Check Yourself questions together and ask Manuel what you’re stuck on.',
  perks:['Ask Manuel what you’re stuck on','Weekly lessons and action steps','Support from people on the same road'],
  rules:['Be kind. Everyone here is building.','No judging anyone’s past','Keep private details private']}
};
const I={
 back:'<path d="M15 18l-6-6 6-6"/>',check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',lock:'<rect x="4" y="10" width="16" height="11" rx="2.5"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 feed:'<path d="M4 6h16M4 12h16M4 18h10"/>',q:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17.3h.01"/>',
 tip:'<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
 heart:'<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/>',
 chat:'<path d="M20 12a8 8 0 0 1-11.8 7L4 20l1.1-4A8 8 0 1 1 20 12z"/>',dots:'<circle cx="5" cy="12" r="1.4"/><circle cx="12" cy="12" r="1.4"/><circle cx="19" cy="12" r="1.4"/>',
 send:'<path d="M5 12h13M13 6l6 6-6 6"/>',x:'<path d="M6 6l12 12M18 6L6 18"/>',pin:'<path d="M12 17v5M8 3h8l-1 6 3 3H6l3-3z"/>',trash:'<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
 user:'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',out:'<path d="M15 4h4v16h-4M10 17l5-5-5-5M15 12H3"/>',arrow:'<path d="M5 12h14M13 6l6 6-6 6"/>',
 upd:'<path d="M4 11l14-6v14L4 13z"/><path d="M8 13v5"/>',book:'<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',people:'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>'
};
const ic=(n,ex='')=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" ${ex}>${I[n]}</svg>`;
const $=s=>document.querySelector(s),esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ini=n=>(n||'?').trim().split(/\s+/).slice(0,2).map(w=>w[0]).join('').toUpperCase();
const ago=d=>{const s=(Date.now()-new Date(d))/1000;if(s<60)return'just now';if(s<3600)return Math.floor(s/60)+'m';if(s<86400)return Math.floor(s/3600)+'h';if(s<604800)return Math.floor(s/86400)+'d';return new Date(d).toLocaleDateString(undefined,{month:'short',day:'numeric'})};
const toast=m=>{let t=$('.toast');if(!t){t=document.createElement('div');t.className='toast';document.body.append(t)}t.textContent=m;t.classList.add('on');clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove('on'),2400)};
const plural=(n,w,pl)=>n+' '+(n===1?w:(pl||w+'s'));

/* ---------- data: Supabase ---------- */
function supaDB(){
 const sb=window.supabase.createClient(CFG.url,CFG.key,{auth:{persistSession:true,autoRefreshToken:true}});
 let admins=null;
 const uid=async()=>(await sb.auth.getSession()).data.session?.user?.id||null;
 const ok=r=>{if(r.error)throw r.error;return r.data};
 return{demo:false,
  async user(){const s=(await sb.auth.getSession()).data.session;return s?{id:s.user.id,email:s.user.email}:null},
  async sendCode(email){ok(await sb.auth.signInWithOtp({email,options:{shouldCreateUser:true}}))},
  async verify(email,token){ok(await sb.auth.verifyOtp({email,token,type:'email'}))},
  async signOut(){await sb.auth.signOut()},
  async profile(){const id=await uid();if(!id)return null;return ok(await sb.from('cm_profiles').select('id,name').eq('id',id).maybeSingle())},
  async saveProfile(name){const id=await uid();ok(await sb.from('cm_profiles').upsert({id,name}))},
  async admins(){if(!admins)admins=new Set(ok(await sb.from('cm_admins').select('user_id')).map(r=>r.user_id));return admins},
  async isAdmin(){const id=await uid();return !!id&&(await this.admins()).has(id)},
  async counts(){const r=await sb.rpc('cm_member_counts');const o={};(r.data||[]).forEach(x=>o[x.community]=+x.members);return o},
  async isMember(c){const id=await uid();if(!id)return false;return !!ok(await sb.from('cm_members').select('user_id').eq('user_id',id).eq('community',c).maybeSingle())},
  async join(c){const id=await uid();const r=await sb.from('cm_members').insert({user_id:id,community:c});if(r.error&&r.error.code!=='23505')throw r.error},
  async leave(c){const id=await uid();ok(await sb.from('cm_members').delete().eq('user_id',id).eq('community',c))},
  async posts(c,kind,before){let q=sb.from('cm_posts').select('id,kind,body,pinned,answered,created_at,author,cm_profiles(name),cm_likes(count),cm_comments(count)').eq('community',c);
   if(kind)q=q.eq('kind',kind);if(before)q=q.lt('created_at',before);else q=q.order('pinned',{ascending:false});
   const rows=ok(await q.order('created_at',{ascending:false}).limit(20));const id=await uid(),ad=await this.admins();
   let mine=new Set();if(rows.length&&id)mine=new Set(ok(await sb.from('cm_likes').select('post_id').eq('user_id',id).in('post_id',rows.map(r=>r.id))).map(r=>r.post_id));
   return rows.map(r=>({id:r.id,kind:r.kind,body:r.body,pinned:r.pinned,answered:r.answered,at:r.created_at,author:r.author,name:r.cm_profiles?.name||'Member',admin:ad.has(r.author),likes:r.cm_likes?.[0]?.count||0,comments:r.cm_comments?.[0]?.count||0,liked:mine.has(r.id),mine:r.author===id}))},
  async publicPosts(c){const r=await sb.from('cm_posts').select('id,kind,body,pinned,created_at,author,cm_profiles(name)').eq('community',c).in('kind',['tip','update']).order('pinned',{ascending:false}).order('created_at',{ascending:false}).limit(3);return (r.data||[]).map(r=>({id:r.id,kind:r.kind,body:r.body,pinned:r.pinned,at:r.created_at,name:r.cm_profiles?.name||'Manuel R. Aragon',admin:true}))},
  async addPost(c,kind,body,pinned){ok(await sb.from('cm_posts').insert({community:c,kind,body,pinned:!!pinned}))},
  async delPost(id){ok(await sb.from('cm_posts').delete().eq('id',id))},
  async pin(id,v){ok(await sb.from('cm_posts').update({pinned:v}).eq('id',id))},
  async comments(pid){const id=await uid(),ad=await this.admins();return ok(await sb.from('cm_comments').select('id,body,created_at,author,cm_profiles(name)').eq('post_id',pid).order('created_at')).map(r=>({id:r.id,body:r.body,at:r.created_at,name:r.cm_profiles?.name||'Member',admin:ad.has(r.author),mine:r.author===id}))},
  async addComment(pid,body){ok(await sb.from('cm_comments').insert({post_id:pid,body}))},
  async delComment(id){ok(await sb.from('cm_comments').delete().eq('id',id))},
  async like(pid,on){const id=await uid();if(on){const r=await sb.from('cm_likes').insert({post_id:pid,user_id:id});if(r.error&&r.error.code!=='23505')throw r.error}else ok(await sb.from('cm_likes').delete().eq('post_id',pid).eq('user_id',id))}
 }}

/* ---------- data: preview (no database yet) ---------- */
function demoDB(){
 const K='cm-demo-v2',now=Date.now(),h=36e5;
 const seed={user:null,profile:null,members:{},posts:[
  {id:1,c:'the-tax-perspective',kind:'update',body:'Welcome to The Tax Perspective community! Ask anything about the book, post your wins, and check the Tips tab every week.',pinned:true,at:now-50*h,name:'Manuel R. Aragon',admin:true,likes:24,cm:[]},
  {id:2,c:'the-tax-perspective',kind:'tip',body:'Keep every receipt for business costs, even the small ones. A $4 parking fee here and there adds up by April.',at:now-20*h,name:'Manuel R. Aragon',admin:true,likes:18,cm:[]},
  {id:3,c:'the-tax-perspective',kind:'question',body:'Can I deduct my home office if I also use the room as a guest room sometimes?',answered:true,at:now-6*h,name:'Maria G.',likes:5,cm:[{id:31,body:'Only if the space is used regularly and only for work. A room that doubles as a guest room usually doesn’t qualify. Chapter 4 walks through it.',at:now-5*h,name:'Manuel R. Aragon',admin:true}]},
  {id:4,c:'the-tax-perspective',kind:'post',body:'Paid my first quarterly estimate on time this year. The checklist in chapter 6 made it simple.',at:now-2*h,name:'Carlos R.',likes:9,cm:[{id:41,body:'Same here, the checklist is gold.',at:now-h,name:'Ana P.'}]},
  {id:5,c:'your-past-is-a-lesson',kind:'update',body:'Welcome! This is a place to build, not to judge. Share where you are, answer the Check Yourself questions, and ask me anything.',pinned:true,at:now-48*h,name:'Manuel R. Aragon',admin:true,likes:31,cm:[]},
  {id:6,c:'your-past-is-a-lesson',kind:'tip',body:'This week: write down the last three times anger made a choice for you. Who was there? What happened right before? Look for the pattern.',at:now-22*h,name:'Manuel R. Aragon',admin:true,likes:22,cm:[]},
  {id:7,c:'your-past-is-a-lesson',kind:'question',body:'How do I say no to family who keep asking for money without feeling like a traitor?',answered:true,at:now-9*h,name:'Jordan T.',likes:7,cm:[{id:71,body:'You can love someone and still say no. Set your rule before the ask, then say it calmly. Chapter 2 has the exact steps.',at:now-8*h,name:'Manuel R. Aragon',admin:true}]},
  {id:8,c:'your-past-is-a-lesson',kind:'post',body:'Day 30 of my new habit. Finished one task every single day, even the bad ones.',at:now-3*h,name:'Dee M.',likes:14,cm:[]}]};
 let S;try{S=JSON.parse(localStorage.getItem(K))||seed}catch(e){S=seed}
 const save=()=>{try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}},w=v=>new Promise(r=>setTimeout(()=>r(v),180));
 let nid=1000;
 return{demo:true,
  async user(){return S.user},async sendCode(email){S.pending=email;return w()},
  async verify(email,code){if(!/^\d{6}$/.test(code))throw new Error('Enter the 6-digit code.');S.user={id:'me',email};save();return w()},
  async signOut(){S.user=null;S.profile=null;S.members={};save()},
  async profile(){return S.profile},async saveProfile(name){S.profile={id:'me',name};save()},
  async isAdmin(){return false},async counts(){return{}},
  async isMember(c){return !!S.members[c]},async join(c){S.members[c]=1;save()},async leave(c){delete S.members[c];save()},
  async posts(c,kind,before){let r=S.posts.filter(p=>p.c===c&&(!kind||p.kind===kind));if(before)return w([]);r.sort((a,b)=>(b.pinned?1:0)-(a.pinned?1:0)||b.at-a.at);
   return w(r.map(p=>({id:p.id,kind:p.kind,body:p.body,pinned:!!p.pinned,answered:!!p.answered,at:p.at,name:p.name,admin:!!p.admin,likes:p.likes+(p.liked?1:0),comments:p.cm.length,liked:!!p.liked,mine:!!p.mine})))},
  async publicPosts(c){return w(S.posts.filter(p=>p.c===c&&p.admin&&(p.kind==='tip'||p.kind==='update')).sort((a,b)=>(b.pinned?1:0)-(a.pinned?1:0)||b.at-a.at).slice(0,3).map(p=>({id:p.id,kind:p.kind,body:p.body,pinned:!!p.pinned,at:p.at,name:p.name,admin:true})))},
  async addPost(c,kind,body){S.posts.push({id:++nid+Date.now()%1e5,c,kind,body,at:Date.now(),name:S.profile?.name||'You',likes:0,cm:[],mine:true});save()},
  async delPost(id){S.posts=S.posts.filter(p=>p.id!==id);save()},async pin(){},
  async comments(pid){const p=S.posts.find(p=>p.id===pid);return w((p?.cm||[]).map(c=>({...c,admin:!!c.admin,mine:!!c.mine})))},
  async addComment(pid,body){const p=S.posts.find(p=>p.id===pid);p.cm.push({id:Date.now(),body,at:Date.now(),name:S.profile?.name||'You',mine:true});save()},
  async delComment(id){S.posts.forEach(p=>p.cm=p.cm.filter(c=>c.id!==id));save()},
  async like(pid,on){const p=S.posts.find(p=>p.id===pid);p.liked=on;save()}
 }}

function staticDB(){
 let P=null;const get=async()=>{if(P)return P;try{const r=await fetch('/community/posts.json',{cache:'no-cache'});P=r.ok?await r.json():{}}catch(e){P={}}return P};
 return{demo:false,stat:true,async user(){return null},async profile(){return null},async isMember(){return false},async isAdmin(){return false},async counts(){return{}},
  async publicPosts(c){const d=await get();return(d[c]||[]).map((p,i)=>({id:i+1,kind:p.kind||'update',body:p.body,pinned:!!p.pinned,at:p.date?Date.parse(p.date):Date.now(),name:'Manuel R. Aragon'})).sort((a,b)=>(b.pinned?1:0)-(a.pinned?1:0)||b.at-a.at)}}}
const SIGNUP=!!(CFG.url&&CFG.key);
const DB=(CFG.url&&CFG.key&&window.supabase)?supaDB():staticDB();

/* ---------- sign-in sheet ---------- */
function sheet(onDone){
 let el=$('#sheet');if(!el){el=document.createElement('div');el.id='sheet';el.className='sh';document.body.append(el)}
 let email='',name='';
 const close=()=>{el.classList.remove('on');document.body.style.overflow=''};
 const frame=h=>{el.innerHTML=`<div class="pn card" role="dialog" aria-modal="true"><button class="cl" aria-label="Close">${ic('x')}</button>${h}</div>`;el.querySelector('.cl').onclick=close;el.onclick=e=>{if(e.target===el)close()};el.classList.add('on');document.body.style.overflow='hidden';const i=el.querySelector('input');if(i)setTimeout(()=>i.focus(),60)};
 const busy=(b,on,t)=>{b.disabled=on;b.innerHTML=on?'<span class="spin"></span>':t};
 const s1=(join=true)=>{frame(`<h2>${join?'Join free':'Welcome back'}</h2><p>${join?'Takes 10 seconds. No password.':'We’ll email you a code.'}</p><form>${join?`<label for="nm">Your name</label><input id="nm" autocomplete="name" maxlength="60" placeholder="Maria G." value="${esc(name)}" required>`:''}<label for="em">Email</label><input id="em" type="email" autocomplete="email" inputmode="email" placeholder="you@example.com" required value="${esc(email)}"><button class="btn gold" type="submit">Send me a code</button><div class="er"></div></form>${join?'<button class="lnk2" type="button" data-s>Already joined? Sign in</button>':''}`);
  const f=el.querySelector('form'),sw=el.querySelector('[data-s]');if(sw)sw.onclick=()=>s1(false);
  f.onsubmit=async e=>{e.preventDefault();const b=f.querySelector('button'),er=f.querySelector('.er');if(join){name=f.nm.value.trim();if(!name){er.textContent='Enter your name.';return}}email=f.em.value.trim().toLowerCase();if(!/^\S+@\S+\.\S+$/.test(email)){er.textContent='Enter a valid email.';return}
   busy(b,true);er.textContent='';try{await DB.sendCode(email);s2()}catch(x){er.textContent=/rate|seconds/i.test(x.message||'')?'Please wait a minute, then try again.':'Could not send the code. Try again.';busy(b,false,'Send me a code')}}};
 const s2=()=>{frame(`<h2>Check your email</h2><p>Enter the 6-digit code we sent to <b>${esc(email)}</b>.${DB.demo?' (Preview: any 6 digits.)':''}</p><form><input id="cd" class="code" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="••••••" aria-label="Code" required style="margin-top:18px"><button class="btn" type="submit">Continue</button><div class="er"></div></form><button class="lnk2" type="button">Change email</button>`);
  const f=el.querySelector('form'),inp=f.cd;inp.oninput=()=>{inp.value=inp.value.replace(/\D/g,'').slice(0,6);if(inp.value.length===6)f.requestSubmit()};
  el.querySelector('.lnk2').onclick=()=>s1(!!name);
  f.onsubmit=async e=>{e.preventDefault();const b=f.querySelector('button'),er=f.querySelector('.er');if(inp.value.length!==6){er.textContent='The code has 6 digits.';return}
   busy(b,true);er.textContent='';try{await DB.verify(email,inp.value);const p=await DB.profile();if(p&&p.name){close();onDone()}else if(name){await DB.saveProfile(name);close();onDone()}else s3()}catch(x){er.textContent='That code didn’t work. Try again.';busy(b,false,'Continue');inp.select()}}};
 const s3=()=>{frame(`<h2>What’s your name?</h2><p>It shows on your posts.</p><form><input id="nm" autocomplete="name" maxlength="60" placeholder="Maria G." required style="margin-top:18px"><button class="btn gold" type="submit">Save</button><div class="er"></div></form>`);
  const f=el.querySelector('form');f.onsubmit=async e=>{e.preventDefault();const b=f.querySelector('button'),er=f.querySelector('.er'),n=f.nm.value.trim();if(!n){er.textContent='Enter a name.';return}
   busy(b,true);try{await DB.saveProfile(n);close();onDone()}catch(x){er.textContent='Could not save. Try again.';busy(b,false,'Save')}}};
 return{open:()=>s1(true),signin:()=>s1(false),name:s3,close};
}

/* ---------- header ---------- */
async function headerMe(){
 const box=$('#me');if(!box)return;const u=await DB.user(),p=u&&await DB.profile();
 if(!u||!p){box.innerHTML='';return}
 const adm=await DB.isAdmin();
 box.innerHTML=`<div class="mn"><button class="av${adm?' adm':''}" id="mb" aria-label="Your account" style="border:0;cursor:pointer">${esc(ini(p.name))}</button><div class="menu card" id="mm"><div style="padding:8px 10px 10px;border-bottom:1px solid var(--line);margin-bottom:4px"><b style="display:block;font:600 14px var(--sans)">${esc(p.name)}</b><small class="mut" style="font-size:12.5px">${esc(u.email)}</small></div><button id="mn1">${ic('user')}Change name</button><button id="mn2">${ic('out')}Sign out</button>${document.body.dataset.community&&!adm?`<button id="mn3" class="dg">${ic('x')}Leave community</button>`:''}</div></div>`;
 const mm=$('#mm');$('#mb').onclick=e=>{e.stopPropagation();mm.classList.toggle('on')};document.addEventListener('click',()=>mm.classList.remove('on'));
 $('#mn1').onclick=()=>sheet(()=>location.reload()).name();
 $('#mn2').onclick=async()=>{await DB.signOut();location.reload()};
 const l3=$('#mn3');if(l3)l3.onclick=async()=>{if(!confirm('Leave this community?'))return;await DB.leave(document.body.dataset.community).catch(()=>{});location.reload()};
}

/* ---------- hub ---------- */
async function hub(){
 const root=$('#app');
 const ORD=['your-past-is-a-lesson','the-tax-perspective'].filter(k=>BOOKS[k]).concat(Object.keys(BOOKS).filter(k=>!['your-past-is-a-lesson','the-tax-perspective'].includes(k)));
 root.innerHTML=`${DB.demo?'<div class="pv">Preview with sample posts. Sign-in goes live once the database is connected.</div>':''}
 <section class="hh"><div class="k">Reader communities</div><h1>Join the reader communities</h1><p>Manuel’s books each have their own space to ask questions, get weekly lessons and grow with other readers.</p>
 <div class="host"><img src="/your-past-is-a-lesson/manuel.jpg" alt=""><div><b>Hosted by Manuel R. Aragon</b><small>${SIGNUP?'Free to join · Sign in with your email':'Free for readers · Access with your purchase ID or email'}</small></div></div></section>
 <div class="cml">${ORD.map(s=>{const b=BOOKS[s];return`<a class="cmr" href="${({'the-tax-perspective':'https://thetaxperspective.com/community','your-past-is-a-lesson':'https://yourpastisalesson.com/community'})[s]}"><span class="cv"><img src="${b.cover}" alt=""></span><span class="tx"><small>Community for this book</small><b>${esc(b.name)}</b><em>${esc(b.about)}</em><span class="ct2" data-c="${s}"></span></span><span class="ar">${ic('arrow')}</span></a>`}).join('')}</div>`;
 const c=await DB.counts().catch(()=>({}));document.querySelectorAll('[data-c]').forEach(e=>{const n=c[e.dataset.c]||0;e.textContent=n?plural(n,'member'):(SIGNUP?'Be one of the first members':'Access opens soon')});
 headerMe();
}


/* ---------- landing (visual community page) ---------- */
const HOOK={
 'your-past-is-a-lesson':{h:'Don’t build your way out alone.',p:'Readers of Your Past Is a Lesson, building together with Manuel.',t:[['q','Ask Manuel','Get unstuck with answers from the author.'],['tip','Weekly lessons','One lesson. One action. Every week.'],['people','Readers like you','People on the same road as you.']],steps:['Get the book','Paste your order ID','Join the circle']},
 'the-tax-perspective':{h:'Tax questions? Ask the author.',p:'Readers of The Tax Perspective, getting clear answers from Manuel.',t:[['q','Ask Manuel','Real answers to your tax questions.'],['tip','Weekly tax tips','New rules and smart moves, every week.'],['people','Readers like you','Families and owners in the same spot.']],steps:['Get the book','Paste your order ID','Ask your first question']}};
async function landing(slug){
 const B=BOOKS[slug],H=HOOK[slug],root=$('#app');document.body.classList.add('lp');
 const buy=B.amazon?`<a class="x-b2" href="${B.amazon}" target="_blank" rel="noopener">${ic('book')}Get the book</a>`:`<span class="x-b2 x-off">${ic('book')}Book coming soon</span>`;
 const sk=(w)=>`<i class="x-sk1" style="width:${w}%"></i>`;
 const mockQ=`<div class="x-mk x-mq"><div class="x-mrow"><span class="x-av2 x-g">R</span><div class="x-ml">${sk(78)}${sk(52)}</div></div><div class="x-mrow x-ans"><span class="x-av2 x-m"><img src="/your-past-is-a-lesson/manuel.jpg" alt=""></span><div class="x-ml"><span class="x-bd2">${ic('check')}Answered by Manuel</span>${sk(90)}${sk(64)}</div></div></div>`;
 const mockL=`<div class="x-mk x-ml2">${[1,2,3].map(n=>`<div class="x-lr${n<3?' x-dn':''}"><span class="x-ck">${n<3?ic('check'):n}</span><b>Lesson ${n}</b>${sk(n<3?48:34)}</div>`).join('')}</div>`;
 const mockR=`<div class="x-mk x-mr"><div class="x-stk">${['A','J','M','D','C'].map((c,k)=>`<span class="x-av2 x-c${k}">${c}</span>`).join('')}<span class="x-av2 x-more">+</span></div><div class="x-rx"><span>${ic('heart')}${sk(30)}</span><span>${ic('chat')}${sk(26)}</span></div></div>`;
 const mocks=[mockQ,mockL,mockR];
 root.innerHTML=`<section class="x-lh"><div class="x-lt"><span class="x-pill"><i></i>Reader community · Free with the book</span><h1>${esc(H.h)}</h1><p>${esc(H.p)}</p><div class="x-cta"><a class="x-b1" href="#access">Get access ${ic('arrow')}</a>${buy}</div><div class="x-hs"><img src="/your-past-is-a-lesson/manuel.jpg" alt=""><span><b>Hosted by Manuel R. Aragon</b><small>Author of the book</small></span></div></div>
 <div class="x-stage"><div class="x-glow"></div><div class="x-bk3"><img src="${B.cover}" alt="${esc(B.name)} cover"></div>
  <div class="x-fc x-f1"><span class="x-fi">${ic('q')}</span><b>Ask Manuel</b></div><div class="x-fc x-f2"><span class="x-fi x-ok">${ic('check')}</span><b>Answered</b></div><div class="x-fc x-f3"><span class="x-fi">${ic('tip')}</span><b>New lesson</b></div></div></section>
 <section class="x-ins"><h2>Inside the community</h2><div class="x-tg">${H.t.map(([i,t,d],k)=>`<div class="x-tc"><div class="x-vis">${mocks[k]}</div><div class="x-tt"><span class="x-ti">${ic(i)}</span><div><b>${esc(t)}</b><small>${esc(d)}</small></div></div></div>`).join('')}</div></section>
 <section class="x-how"><h2>Get in, in 3 steps</h2><div class="x-st">${H.steps.map((x,k)=>`<div class="x-sp"><span class="x-n">${k+1}</span><b>${esc(x)}</b>${k===0?(B.amazon?`<a href="${B.amazon}" target="_blank" rel="noopener">Buy on Amazon ${ic('arrow')}</a>`:'<em>Coming soon</em>'):''}</div>`).join(`<span class="x-sa">${ic('arrow')}</span>`)}</div></section>
 <section class="x-ga" id="access"><div class="x-gac"><div class="x-gcv"><img src="${B.cover}" alt=""></div><div class="x-gf"><h2>Get access</h2><p>Paste your purchase ID or email and get access to the community.</p><form id="af" novalidate><input id="aid" type="text" inputmode="email" autocomplete="email" placeholder="Amazon order ID or email" aria-label="Amazon order ID or email"><button class="x-b1" type="submit">Get access ${ic('arrow')}</button></form><div class="x-am" id="am" role="status"></div>${B.amazon?`<a class="x-gb" href="${B.amazon}" target="_blank" rel="noopener">No book yet? Get it on Amazon ${ic('arrow')}</a>`:''}</div></div></section>
 <section class="x-fm" id="fm" hidden><h2>From Manuel</h2><div class="list" id="pub"></div></section>`;
 const f=$('#af'),i=$('#aid'),m=$('#am');f.onsubmit=e=>{e.preventDefault();const v=i.value.trim();const ok=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)||/^(\d{3}|D\d{2})-\d{7}-\d{7}$/i.test(v);
  if(!ok){m.className='x-am x-er';m.textContent='Enter the email you bought with, or an order ID like 112-1234567-1234567.';i.focus();return}
  m.className='x-am x-ok';m.innerHTML='<b>You’re in!</b> Opening the community…';if(window.CMX)setTimeout(()=>{window.scrollTo(0,0);CMX.enter(v)},450)};
 const pub=await DB.publicPosts(slug).catch(()=>[]);if(pub.length){$('#fm').hidden=false;$('#pub').innerHTML=pub.map(p=>`<article class="card post${p.kind==='tip'?' tipc':''}"><div class="hd"><div class="av adm">MA</div><div class="who"><b>${esc(p.name)} <span class="tag au">Author</span></b><small>${ago(p.at)}</small></div></div><p class="bd">${esc(p.body)}</p></article>`).join('')}
}

/* ---------- community ---------- */
async function community(slug){
 const B=BOOKS[slug],root=$('#app');
 let u=null,prof=null,mem=false,adm=false,posts=[],more=true;
 root.innerHTML=`<section class="chero"><div class="ctx"><div class="k2">Reader community</div><h1>${esc(B.name)}</h1><p class="ab">${esc(B.about)}</p><ul class="pk">${B.perks.map(x=>`<li>${ic('check')}${esc(x)}</li>`).join('')}</ul><div class="host"><img src="/your-past-is-a-lesson/manuel.jpg" alt=""><div><b>Hosted by Manuel R. Aragon</b><small>Author · answers your questions</small></div></div></div>
 <div class="card acc" id="access"><div class="ai">${ic('lock')}</div><h2>Get access</h2><p>Paste your purchase ID or email and get access to the community.</p><form id="af" novalidate><input id="aid" type="text" inputmode="email" autocomplete="email" placeholder="Amazon order ID or email" aria-label="Amazon order ID or email"><button class="btn" type="submit">Get access ${ic('arrow')}</button></form><small class="hn">Your order ID is in your Amazon order details, for example <i>112-1234567-1234567</i>.</small><div class="am" id="am" role="status"></div>${B.amazon?`<a class="gb" href="${B.amazon}" target="_blank" rel="noopener">Don’t have the book yet? Get it on Amazon ${ic('arrow')}</a>`:''}</div></section>
 <div id="act" hidden></div><div id="mc" hidden></div><div id="main"></div>`;
 (()=>{const f=$('#af'),i=$('#aid'),m=$('#am');f.onsubmit=e=>{e.preventDefault();const v=i.value.trim();const ok=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)||/^(\d{3}|D\d{2})-\d{7}-\d{7}$/i.test(v);
  if(!ok){m.className='am er';m.textContent='Enter the email you bought with, or an Amazon order ID like 112-1234567-1234567.';i.focus();return}
  if(!SIGNUP){m.className='am ok';m.innerHTML='<b>Thanks!</b> Access opens soon. Come back here and enter the same order ID or email to get in.';return}
  startJoin()}})();
 const sh=sheet(async()=>{await refreshUser();if(!mem){await joinNow()}else{render();load()}});
 async function joinNow(){try{await DB.join(slug);mem=true;toast('Welcome! You’re in.');counts();render();load()}catch(e){toast('Could not join. Try again.')}}
 const startJoin=async()=>{if(u&&prof)return joinNow();if(u&&!prof)return sh.name();sh.open()};
 async function counts(){}
 async function refreshUser(){u=await DB.user();prof=u&&await DB.profile();mem=!!(u&&prof)&&await DB.isMember(slug);adm=!!u&&await DB.isAdmin();if(adm)mem=true;headerMe()}
 function render(){
  if(!SIGNUP){$('#act').innerHTML='<span class="soonp"><i></i>Member sign-up opens soon</span>';return}
  $('#act').innerHTML=mem?'':`<button class="btn gold" id="jn">Join free</button>`;
  if(!mem)$('#jn').onclick=startJoin;
 }
 function composer(){
  if(!mem)return'';
  const opts=adm?[['post','Post','feed'],['tip','Tip','tip'],['update','Update','upd']]:[['post','Share','feed'],['question','Ask Manuel','q']];
  return`<div class="card cmp"><div class="row"><div class="av${adm?' adm':''}">${esc(ini(prof?.name))}</div><textarea id="tx" rows="2" maxlength="4000" placeholder="${adm?'Write to your readers…':'Share something or ask Manuel a question…'}"></textarea></div><div class="bar"><div class="kinds">${opts.map(([k,l,i],n)=>`<button class="chip${n?'':' on'}" data-kind="${k}">${ic(i)}${l}</button>`).join('')}${adm?`<button class="chip" data-pin>${ic('pin')}Pin</button>`:''}</div><button class="btn sm" id="ps" disabled>Post</button></div></div>`}
 function postHTML(p){
  const tags=[p.admin?`<span class="tag au">Author</span>`:'',p.pinned?`<span class="tag pin">${ic('pin')}Pinned</span>`:'',p.kind==='tip'?`<span class="tag tip">${ic('tip')}Tip</span>`:'',p.kind==='question'?(p.answered?`<span class="tag ok">${ic('check')}Answered</span>`:`<span class="tag q">Question</span>`):''].join('');
  const canDel=p.mine||adm;
  return`<article class="card post${p.kind==='tip'?' tipc':''}${p.pinned?' pinc':''}" data-id="${p.id}"><div class="hd"><div class="av${p.admin?' adm':''}">${esc(ini(p.name))}</div><div class="who"><b>${esc(p.name)} ${tags}</b><small>${ago(p.at)}</small></div>${canDel?`<div class="mn"><button class="x2 btn soft sm" style="width:36px;padding:0" aria-label="More">${ic('dots')}</button><div class="menu card">${adm?`<button data-a="pin">${ic('pin')}${p.pinned?'Unpin':'Pin to top'}</button>`:''}<button class="dg" data-a="del">${ic('trash')}Delete</button></div></div>`:''}</div>
  <p class="bd">${esc(p.body)}</p><div class="acts"><button class="lk${p.liked?' on':''}" aria-label="Like">${ic('heart')}<span>${p.likes||''}</span></button><button class="cb">${ic('chat')}<span>${p.comments?plural(p.comments,'reply','replies').replace('replys','replies'):'Reply'}</span></button></div><div class="cms"></div></article>`}
 async function openComments(art,p,focus){
  const box=art.querySelector('.cms');box.classList.add('on');box.innerHTML='<div class="sk" style="height:56px;margin-top:8px"></div>';
  const list=await DB.comments(p.id).catch(()=>[]);
  box.innerHTML=list.map(c=>`<div class="cmt${c.admin&&p.kind==='question'?' ans':''}"><div class="av${c.admin?' adm':''}">${esc(ini(c.name))}</div><div class="bx"><b>${esc(c.name)}${c.admin?`<span class="tag au">${p.kind==='question'?'Answer':'Author'}</span>`:''}<small>${ago(c.at)}</small></b><p>${esc(c.body)}</p></div>${c.mine||adm?`<button class="x" data-c="${c.id}" aria-label="Delete">${ic('x')}</button>`:''}</div>`).join('')+
   `<div class="rp"><textarea rows="1" maxlength="2000" placeholder="Write a reply…"></textarea><button aria-label="Send" disabled>${ic('send')}</button></div>`;
  const ta=box.querySelector('.rp textarea'),sb=box.querySelector('.rp button');grow(ta);ta.addEventListener('input',()=>sb.disabled=!ta.value.trim());
  ta.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey&&matchMedia('(pointer:fine)').matches){e.preventDefault();sb.click()}});
  sb.onclick=async()=>{const v=ta.value.trim();if(!v)return;sb.disabled=true;try{await DB.addComment(p.id,v);p.comments++;if(adm&&p.kind==='question')p.answered=true;const n=document.createElement('div');n.innerHTML=postHTML(p);art.replaceWith(n.firstChild);const a2=$(`.post[data-id="${p.id}"]`);wirePost(a2,p);openComments(a2,p)}catch(e){toast('Could not send. Try again.');sb.disabled=false}};
  box.querySelectorAll('.x').forEach(x=>x.onclick=async()=>{if(!confirm('Delete this reply?'))return;await DB.delComment(+x.dataset.c).catch(()=>toast('Could not delete.'));p.comments=Math.max(0,p.comments-1);openComments(art,p)});
  if(focus)ta.focus()}
 function wirePost(art,p){
  const lk=art.querySelector('.lk');lk.onclick=async()=>{if(!mem)return startJoin();p.liked=!p.liked;p.likes+=p.liked?1:-1;lk.classList.toggle('on',p.liked);lk.querySelector('span').textContent=p.likes||'';try{await DB.like(p.id,p.liked)}catch(e){toast('Could not save your like.')}};
  art.querySelector('.cb').onclick=()=>{const b=art.querySelector('.cms');if(b.classList.contains('on')){b.classList.remove('on');return}openComments(art,p,true)};
  const mb=art.querySelector('.x2');if(mb){const m=mb.nextElementSibling;mb.onclick=e=>{e.stopPropagation();document.querySelectorAll('.post .menu.on').forEach(x=>x!==m&&x.classList.remove('on'));m.classList.toggle('on')};
   m.querySelectorAll('[data-a]').forEach(b=>b.onclick=async()=>{m.classList.remove('on');if(b.dataset.a==='del'){if(!confirm('Delete this post?'))return;try{await DB.delPost(p.id);art.remove();toast('Deleted.')}catch(e){toast('Could not delete.')}}else{try{await DB.pin(p.id,!p.pinned);load()}catch(e){toast('Could not pin.')}}})}}
 const grow=t=>{const f=()=>{t.style.height='auto';t.style.height=Math.min(t.scrollHeight,260)+'px'};t.addEventListener('input',f);f()};
 async function load(){if(!$('#main'))return;
  const M=$('#main');
  if(!mem){
   const tiles=[['q','Ask Manuel','Post your question. Manuel answers in the community.'],['tip','Weekly lessons','A short lesson and action step from Manuel every week.'],['people','Reader posts','Share wins and setbacks with people on the same road.']];
   M.innerHTML=`<div class="card intro"><div class="k">Inside the community</div><div class="tiles">${tiles.map(([i,h,t])=>`<div class="tl"><span>${ic(i)}</span><b>${h}</b><p>${t}</p></div>`).join('')}</div></div>
   <div class="sec"><h2>From Manuel</h2><span class="mut">Open to everyone</span></div><div class="list" id="pub"><div class="sk"></div></div>
   <div class="sec"><h2>Member posts</h2><span class="mut">Members only</span></div>
   <div class="lockwrap"><div class="ghost" aria-hidden="true">${[['Reader','Day 30 of my new habit. One task every single day.'],['Reader','How do I say no without feeling guilty?']].map(([n,t])=>`<div class="card post"><div class="hd"><div class="av">R</div><div class="who"><b>${n}</b><small>today</small></div></div><p class="bd">${t}</p></div>`).join('')}</div>
   ${SIGNUP?`<div class="card lockc"><div class="ic">${ic('lock')}</div><h3>Join free to read and post</h3><p>Name and email. No password.</p><button class="btn gold" id="jn2">Join free</button>${u?'':'<button class="lnk2" id="si">Already joined? Sign in</button>'}</div>`:`<div class="card lockc"><div class="ic">${ic('lock')}</div><h3>Member posts open soon</h3><p>Access is on the way. Soon you can get in with your order ID or email to post and ask Manuel questions.</p></div>`}</div>`;
   if($('#jn2'))$('#jn2').onclick=startJoin;const si=$('#si');if(si)si.onclick=()=>sh.signin();
   const pub=await DB.publicPosts(slug).catch(()=>[]);const P=$('#pub');if(!P)return;
   P.innerHTML=pub.length?pub.map(p=>`<article class="card post${p.kind==='tip'?' tipc':''}${p.pinned?' pinc':''}"><div class="hd"><div class="av adm">MA</div><div class="who"><b>${esc(p.name)} <span class="tag au">Author</span>${p.kind==='tip'?`<span class="tag tip">${ic('tip')}Tip</span>`:''}</b><small>${ago(p.at)}</small></div></div><p class="bd">${esc(p.body)}</p></article>`).join(''):`<div class="card empty"><h3>First lesson coming soon</h3><p>${SIGNUP?'Join now and you’ll see it the day it’s posted.':'Manuel’s first post will appear here. Check back soon.'}</p></div>`;
   return}
  M.innerHTML=composer()+'<div class="list" id="ls"><div class="sk"></div><div class="sk"></div></div><div class="more" id="mo"></div>';
  const tx=$('#tx');if(tx){grow(tx);const ps=$('#ps');tx.addEventListener('input',()=>ps.disabled=!tx.value.trim());
   let kind=adm?'post':'post',pin=false;
   M.querySelectorAll('[data-kind]').forEach(c=>c.onclick=()=>{kind=c.dataset.kind;M.querySelectorAll('[data-kind]').forEach(x=>x.classList.toggle('on',x===c));ps.textContent=kind==='question'?'Ask':'Post';tx.focus()});
   const pb=M.querySelector('[data-pin]');if(pb)pb.onclick=()=>{pin=!pin;pb.classList.toggle('on',pin)};
   ps.onclick=async()=>{const v=tx.value.trim();if(!v)return;ps.disabled=true;ps.innerHTML='<span class="spin"></span>';try{await DB.addPost(slug,kind,v,pin);toast(kind==='question'?'Sent. Manuel will answer here.':'Posted.');load()}catch(e){toast('Could not post. Try again.');ps.disabled=false;ps.textContent=kind==='question'?'Ask':'Post'}}}
  try{posts=await DB.posts(slug,'')}catch(e){$('#ls').innerHTML=`<div class="card empty"><h3>Could not load posts</h3><p>Check your connection and try again.</p></div>`;return}
  more=posts.length===20;draw()}
 function draw(){const L=$('#ls');if(!posts.length){L.innerHTML=`<div class="card empty"><h3>No posts yet</h3><p>Say hello or ask Manuel the first question.</p></div>`;$('#mo').innerHTML='';return}
  L.innerHTML=posts.map(postHTML).join('');posts.forEach(p=>wirePost(L.querySelector(`.post[data-id="${p.id}"]`),p));
  $('#mo').innerHTML=more?'<button class="btn soft" id="mb2">Show more</button>':'';const mb=$('#mb2');if(mb)mb.onclick=async()=>{mb.disabled=true;const last=posts[posts.length-1];const n=await DB.posts(slug,'',last.at).catch(()=>[]);const seen=new Set(posts.map(p=>p.id));posts=posts.concat(n.filter(p=>!seen.has(p.id)));more=n.length===20;draw()}}
 document.addEventListener('click',()=>document.querySelectorAll('.post .menu.on').forEach(x=>x.classList.remove('on')));
 await refreshUser();counts();render();load();
 document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'&&mem&&!document.querySelector('.cms.on')&&!($('#tx')&&$('#tx').value))load()});
}

const slug=document.body.dataset.community;
if(slug&&BOOKS[slug]){if(window.CMX&&CMX.active())CMX.boot();else if(SIGNUP)community(slug);else landing(slug)}else hub();
})();
