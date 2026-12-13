/* Reader community: member area (preview mode, data kept in this browser only) */
(()=>{
const slug=document.body.dataset.community;if(!slug)return;
const KEY='cmx2-'+slug,H=36e5,D=864e5,NOW=Date.now();
const I={
 home:'<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20h14V9.5"/><path d="M10 20v-6h4v6"/>',
 feed:'<path d="M4 6h16M4 12h16M4 18h10"/>',
 q:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17.3h.01"/>',
 tip:'<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
 book:'<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',
 cal:'<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 people:'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
 heart:'<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/>',
 chat:'<path d="M20 12a8 8 0 0 1-11.8 7L4 20l1.1-4A8 8 0 1 1 20 12z"/>',
 check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',send:'<path d="M5 12h13M13 6l6 6-6 6"/>',x:'<path d="M6 6l12 12M18 6L6 18"/>',
 pin:'<path d="M12 17v5M8 3h8l-1 6 3 3H6l3-3z"/>',arrow:'<path d="M5 12h14M13 6l6 6-6 6"/>',lock:'<rect x="4" y="10" width="16" height="11" rx="2.5"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 out:'<path d="M15 4h4v16h-4M10 17l5-5-5-5M15 12H3"/>',user:'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 trophy:'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M9 21h6M10 17h4"/>',
 video:'<rect x="3" y="6" width="13" height="12" rx="2.5"/><path d="M16 10.5 21 8v8l-5-2.5"/>',
 pen:'<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',more:'<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',bell:'<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
 spark:'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>'
};
const ic=(n,c='')=>`<svg class="${c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${I[n]||''}</svg>`;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ini=n=>(n||'?').trim().split(/\s+/).slice(0,2).map(w=>w[0]).join('').toUpperCase();
const ago=t=>{const s=(Date.now()-t)/1e3;if(s<60)return'just now';if(s<3600)return Math.floor(s/60)+'m';if(s<86400)return Math.floor(s/3600)+'h';if(s<604800)return Math.floor(s/86400)+'d';return new Date(t).toLocaleDateString('en-US',{month:'short',day:'numeric'})};
const COL=['#C9A24E','#3B6EA5','#2F8F6B','#B4546A','#6B5BB5','#D27A3A','#2B8C9E'];
const col=n=>{let h=0;for(const c of n||'')h=(h*31+c.charCodeAt(0))>>>0;return COL[h%COL.length]};
const av=(n,cls='',me)=>n==='Manuel R. Aragon'?`<span class="mx-av ${cls} mx-man"><img src="/your-past-is-a-lesson/manuel.jpg" alt=""></span>`:`<span class="mx-av ${cls}" style="background:${me?'var(--acc)':col(n)}">${esc(ini(n))}</span>`;
const M='Manuel R. Aragon';

/* ---------------- content per community (from the books) ---------------- */
const C={
'the-tax-perspective':{
 name:'The Tax Perspective',learnName:'Weekly tips',learnShort:'Tips',unit:'tip',
 welcome:'Welcome to The Tax Perspective community. Ask your tax questions, share your wins and check the weekly tip. One rule: general guidance here, never your full SSN or account numbers.',
 chapters:[[1,'The Tax Perspective','Why the way you think about taxes matters more than any single deduction'],[2,'How the System Actually Works','Income, deductions, credits and brackets, explained in plain English'],[3,'The Paper Trail','Simple record-keeping that saves money, time and stress'],[4,'Your Family, Your Return','Filing status, dependents and the credits that matter most to households'],[5,'Paychecks, Withholding and the Refund Myth','Getting your W-4 right, and the new deductions for tips and overtime'],[6,'Home, Health and Giving','Itemizing, homeownership, medical costs and charitable gifts'],[7,'Building Wealth the Tax-Smart Way','Retirement accounts, Roth decisions, children’s accounts and investments'],[8,'When Life Changes, Your Taxes Change','Marriage, divorce, babies, new jobs, moves, loss and retirement'],[9,'Starting Right','Choosing a business structure and setting up for success'],[10,'Self-Employment Tax and Quarterly Payments','Paying as you go, and protecting your cash flow'],[11,'Deductions That Belong to You','The business write-offs owners miss most, and how to claim them safely'],[12,'Books, Payroll and Contractors','Running clean numbers, paying people correctly and staying compliant'],[13,'When the IRS Writes','Notices, audits, penalties and your rights as a taxpayer'],[14,'Scams, Identity Theft and Digital Safety','Protecting your refund, your identity and your business'],[15,'Your Year-Round Tax Calendar','Key dates, a planning rhythm, and choosing the right professional']],
 learn:[
  ['Plan before the year ends','The most valuable tax decisions are made before December 31, not in April.','Put a 30-minute tax check-in in your calendar for October.',15],
  ['Twenty minutes a month','Organized records help you claim everything you deserve and defend it if anyone asks.','Make one folder for this year’s tax papers and receipts.',3],
  ['Photograph receipts the same day','Thermal paper receipts can fade within months. A photo in your tax folder is your insurance.','Snap every receipt you got this week.',3],
  ['Deduction or credit?','Deductions reduce the income you’re taxed on. Credits cut your tax dollar for dollar.','Check which credits your family qualified for last year.',2],
  ['Single parent? Check head of household','For 2026 the head of household standard deduction is $24,150, compared with $16,100 for single filers.','Check your filing status before you file.',4],
  ['Update your W-4 at life changes','Marriage, divorce, a baby, a second job or a side business are when withholding falls out of balance.','Look at your last pay stub and your W-4 this week.',5],
  ['An extension is not more time to pay','An extension gives you more time to file. If you expect to owe, pay what you can by April 15.','Estimate what you’ll owe before the deadline.',15],
  ['Request an Identity Protection PIN','It protects your refund and your return from being filed by someone else.','Set a reminder to request your IP PIN from the IRS.',14]],
 extra:{title:'Tax calendar',icon:'cal',note:'Calendar-year taxpayers. If a date falls on a weekend or holiday, it generally moves to the next business day. From Chapter 15.',
  rows:[['Jan 15','Fourth-quarter estimated tax payment for the prior year'],['Jan 31','Employers send W-2s; businesses send and file 1099-NEC'],['Mid-Feb','Earliest refunds that include the EITC or additional child tax credit'],['Mar 15','Partnership and S corporation returns or extensions'],['Apr 15','Individual returns or extension; first-quarter estimated payment; last day for prior-year IRA and HSA contributions'],['Jun 15','Second-quarter estimated tax payment'],['Sep 15','Third-quarter estimated payment; extended partnership and S corporation returns'],['Oct 15','Extended individual returns'],['Dec 31','Most year-end tax moves: 401(k) contributions, charitable gifts, tax-loss harvesting']]},
 events:[['Live Q&A: Your first tax questions of 2027','Bring your questions about the new tax year.',+22],['Small business night: quarterly payments','How to estimate and pay as you go.',+50],['Office hours: getting ready for April 15','What to gather before you file.',+78]],
 members:[['Maria G.','Phoenix, AZ','Single mom, 2 kids'],['Carlos R.','Denver, CO','Food truck owner'],['Ana P.','Houston, TX','Hair stylist, 1099'],['James W.','Aurora, CO','New homeowner'],['Priya S.','Austin, TX','Freelance designer'],['Tom B.','Thornton, CO','Retiring next year'],['Lena K.','Dallas, TX','Just married'],['Marcus J.','Westminster, CO','Rideshare driver']],
 posts:[
  {k:'update',by:M,b:'Welcome to The Tax Perspective community! Ask anything about the book, post your wins, and check the weekly tip. Please never post your SSN or account numbers.',pin:1,t:50,l:24},
  {k:'question',by:'Maria G.',b:'Can I deduct my home office if I also use the room as a guest room sometimes?',t:30,l:6,ans:'The space has to be used regularly and exclusively for business, so a room that doubles as a guest room usually doesn’t qualify. It’s also for self-employed people, not employees. Chapter 11 walks through it.'},
  {k:'post',by:'Carlos R.',b:'Paid my first quarterly estimate on time this year. Chapter 10 made it simple.',t:20,l:9,c:[['Ana P.','Same here. Setting money aside every week helped.']]},
  {k:'tip',by:M,b:'Don’t file the moment your W-2 arrives if you’re still expecting other forms. Brokerage 1099s often arrive in mid-February or later.',t:12,l:18},
  {k:'question',by:'Priya S.',b:'A client paid me $1,500 this year and I didn’t get a 1099. Do I still report it?',t:8,l:4,ans:'Yes. Starting with the 2026 tax year, businesses generally only send a 1099-NEC for $2,000 or more. That doesn’t make smaller amounts tax-free. Report all of it.'},
  {k:'win',by:'Lena K.',b:'We updated both our W-4s after the wedding. No more surprise at tax time, I hope!',t:5,l:11},
  {k:'question',by:'Tom B.',b:'Is it worth talking to someone before I retire next year?',t:2,l:3}]},
'your-past-is-a-lesson':{
 name:'Your Past Is a Lesson',learnName:'Weekly lessons',learnShort:'Lessons',unit:'lesson',
 welcome:'Welcome. This is a place to build, not to judge. Share where you are, work through the Check Yourself questions, and ask Manuel what you’re stuck on.',
 chapters:[[1,'The 10-Second Trap',['When did anger make a choice for you in the last month, before you had time to think it through? What did it cost you?','What are the three triggers that keep pulling you off track, and what do they have in common?','Who could you call the next time you feel alone, abandoned, or ignored, and when did you last ask that person for help?']],
  [2,'Outgrowing the Crab Bucket',['Who in your life gets quiet, sarcastic, or angry when you make progress, and what do they usually say?','Which person on your list would you call if you were in real trouble, and would they help you climb or pull you back down?','What favor, loan, or shortcut have you been asked for, or might be asked for, and what will you say the next time it comes?']],
  [3,'The Wide Perspective',['When a bad day hits, what is the first thing you tell yourself about what you do not have?','Am I free, am I clear-headed, and can I still build my own way out? Which of those three would you have to answer no to today, and what are you doing about it?','What frustration have you carried for weeks that you could flip into a reminder of what you still have, and what is stopping you from writing it down?']],
  [4,'Hustler vs. Builder',['What are you working for this week, and will any of that work still matter ten years from now?','Who do you know who already does the work you want, and when did you last watch them work instead of guessing what they do?','What question have you been holding back because you did not want to look like you did not know, and what is the one smart question you will ask first?']],
  [5,'Doing the Math on Your Life',['Have you ever started a goal without adding up the full cost, including the pay you would not earn while you trained? What did you find out later that you wish you had known first?','If your Plan B cost more than you could pay back in two years, which part of the plan are you hoping will cover the gap?','What need in your city will still be there in ten years, and have you written down what it would cost you to get into that work?']],
  [6,'Buying Your Freedom',['If your car needed a $500 repair this week, where would the money come from, and what would you have to give up to pay for it?','Do you know your take-home pay and your monthly needs to the dollar? If not, what is stopping you from finding out this week?','Which flex expense are you defending right now, and would you still defend it after you wrote down what it costs over a year?']],
  [7,'Wearing the Scarlet Letter',['What have you blamed on your past in the last month that you could own in one plain sentence instead?','Whose judgment are you waiting on before you take your next step, and what would you do this week if their answer did not matter?','What form, application, or conversation have you avoided because you were afraid of what the reader would see on the page?']],
  [8,'Success Isn’t Just Working 15 Hours a Day',['When someone asks why you are not home, what do you say first, and how often is that answer the whole truth?','If you were out for two weeks next month, which part of your work would stop, and who could keep it going?','What family time have you moved or canceled this month because a task felt more urgent, and did that task really need you?']],
  [9,'Walking in the World for Others',['Which younger person is watching how you handle pain, money, and your word right now, and what are they learning from you?','When did you last talk with a young person from your family or block, and did you leave them with a path they could actually see?','What are you putting off that a younger person needs from you, and what will you do about it this week?']]],
 learn:[
  ['Catch the 10 seconds','Anger can make a choice for you before you have time to think it through.','Write down the last three times it happened, and what came right before.',1],
  ['Know who pulls you down','Some people get quiet, sarcastic or angry when you make progress.','Decide now what you’ll say the next time someone asks for a favor or a shortcut.',2],
  ['Free, clear-headed, building','On a bad day, check three things: am I free, am I clear-headed, can I still build my own way out?','Turn one long-held frustration into a written reminder of what you still have.',3],
  ['Watch a builder','A hustler works for this week. A builder asks what will still matter in ten years.','Find someone doing the work you want and watch how they work.',4],
  ['Add up the full cost','Count everything a goal costs, including the pay you won’t earn while you train.','Write down what it would cost to get into the work you want.',5],
  ['Know your numbers to the dollar','Money gives you room to make real choices.','Write your take-home pay and your monthly needs this week.',6],
  ['Own it in one sentence','Stop waiting on other people’s judgment before your next step.','Fill out the form or start the conversation you’ve been avoiding.',7],
  ['Somebody is watching','A younger person is learning from how you handle pain, money and your word.','Spend time with one young person this week and leave them a path they can see.',9]],
 extra:{title:'Check Yourself journal',icon:'pen'},
 events:[['Live circle: the 10-Second Trap','Talk through Chapter 1 with Manuel and other readers.',+20],['Money night: doing the math on your life','Chapters 5 and 6, live.',+48],['Open Q&A with Manuel','Ask what you’re stuck on.',+76]],
 members:[['Jordan T.','Denver, CO','Starting over at 34'],['Dee M.','Pueblo, CO','30-day habit streak'],['Ray L.','Commerce City, CO','Learning a trade'],['Sofia N.','Albuquerque, NM','First business'],['Andre W.','Aurora, CO','Dad of two'],['Kim H.','Lakewood, CO','Back in school'],['Luis V.','El Paso, TX','Saving for a truck'],['Tasha B.','Brighton, CO','Mentoring her nephew']],
 posts:[
  {k:'update',by:M,b:'Welcome! This is a place to build, not to judge. Share where you are, answer the Check Yourself questions, and ask me anything.',pin:1,t:48,l:31},
  {k:'tip',by:M,b:'This week: write down the last three times anger made a choice for you. Who was there? What happened right before? Look for the pattern.',t:22,l:22},
  {k:'question',by:'Jordan T.',b:'How do I say no to family who keep asking for money without feeling like a traitor?',t:9,l:7,ans:'Decide what you’ll say before the ask comes, then say it calmly. You can love someone and still say no. Chapter 2 is about exactly this.'},
  {k:'win',by:'Dee M.',b:'Day 30 of my new habit. Finished one task every single day, even the bad ones.',t:6,l:14,c:[['Andre W.','That’s huge. Keep going.']]},
  {k:'post',by:'Ray L.',b:'Did the math from Chapter 5 on the welding program, including the pay I won’t earn while I train. Still worth it, and now I have a plan.',t:4,l:9},
  {k:'question',by:'Kim H.',b:'How do I stop waiting for people’s approval before I apply for things?',t:1,l:2}]}
}[slug];
if(!C)return;

/* ---------------- state (this browser only) ---------------- */
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY))}catch(e){return null}};
let S=load();
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
function seed(email,name){
 let id=1;const posts=C.posts.map(p=>({id:id++,k:p.k,by:p.by,b:p.b,pin:!!p.pin,at:NOW-p.t*H,l:p.l,liked:false,
  c:[...(p.ans?[{id:id++,by:M,b:p.ans,at:NOW-(p.t-1)*H,ans:true}]:[]),...(p.c||[]).map(([by,b])=>({id:id++,by,b,at:NOW-(p.t-1)*H}))]}));
 return{email,name,joined:NOW,posts,nid:1000,read:{},done:{},notes:{},rsvp:{},seen:{}};
}
window.CMX={active:()=>!!(S&&S.email),enter(email){S=seed(email,'');save();boot()},boot};

/* ---------------- shell ---------------- */
const VIEWS=[['ask','Ask Manuel','q'],['learn',C.learnName,'tip'],['book','Quiz','trophy']];
const EXTRA=['members','calendar','journalv','rules'];
const AMZ=slug==='the-tax-perspective'?'https://www.amazon.com/dp/B0HVKPRMJW':'https://www.amazon.com/dp/B0HTQSGSSM';
const RULES=slug==='the-tax-perspective'?['Be kind and respectful','No personal tax IDs or account numbers','General guidance, not personal tax advice']:['Be kind. Everyone here is building.','No judging anyone\u2019s past','Keep private details private'];
let view='home';
function boot(){
 if(!S)return;document.body.classList.remove('lp');document.body.classList.add('mx-on');
 const hb=document.querySelector('.ch .hb');if(hb)hb.remove();
 const me=document.querySelector('#me');if(me){me.innerHTML=`<button class="mx-meb" id="mxm" aria-label="Your account">${av(S.name||'You','sm',1)}</button>`;me.querySelector('#mxm').onclick=drawer}
 const app=document.querySelector('#app');app.className='wrap mx';
 app.innerHTML=` <div class="mx-grid"><aside class="mx-side"><nav class="mx-nav" id="mxnav">${VIEWS.map(([k,t,i])=>`<button data-v="${k}">${ic(i)}<span>${esc(t)}</span></button>`).join('')}<button class="mx-more">${ic('more')}<span>More</span></button></nav>
 <div class="mx-bk"><img src="${slug==='the-tax-perspective'?'/img/ttp.webp':'/img/ypl.webp'}" alt=""><div><b>${esc(C.name)}</b><small>${progress()}% read</small><i><em style="width:${progress()}%"></em></i></div></div><p class="mx-note"><b>Preview</b> · sample data, saved in this browser only</p></aside>
 <section class="mx-main" id="mxv"></section></div>
 <nav class="mx-tab" id="mxtab">${VIEWS.map(([k,t,i])=>`<button data-v="${k}">${ic(i)}<span>${esc(k==='learn'?C.learnShort:k==='ask'?'Ask':t)}</span></button>`).join('')}<button class="mx-more">${ic('more')}<span>More</span></button></nav>`;
 document.querySelectorAll('.mx-more').forEach(b=>b.onclick=drawer);
 document.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>go(b.dataset.v));
 if(!S.name)askName();
 const h=(location.hash||'').slice(1);go(h||'ask',true);
}
function go(v,first){if(!VIEWS.some(x=>x[0]===v)&&!EXTRA.includes(v))v='ask';view=v;document.querySelectorAll('[data-v]').forEach(b=>b.classList.toggle('on',b.dataset.v===v));
 if(!first)history.replaceState(null,'','#'+v);const el=document.querySelector('#mxv');el.innerHTML='';({ask,learn,book,members,calendar,journalv,rules})[v](el);document.querySelectorAll('.mx-more').forEach(b=>b.classList.toggle('on',EXTRA.includes(v)));
 if(!first)window.scrollTo({top:0,behavior:'smooth'});side()}
function side(){const b=document.querySelector('.mx-bk small'),i=document.querySelector('.mx-bk em');if(b){b.textContent=progress()+'% read';i.style.width=progress()+'%'}}
const progress=()=>Math.round(Object.keys(S.read).length/C.chapters.length*100);
function toast(t){let e=document.querySelector('.mx-toast');if(!e){e=document.createElement('div');e.className='mx-toast';document.body.append(e)}e.textContent=t;e.classList.add('on');clearTimeout(e._t);e._t=setTimeout(()=>e.classList.remove('on'),2200)}
function modal(h,on){let el=document.createElement('div');el.className='mx-mod';el.innerHTML=`<div class="mx-mc" role="dialog" aria-modal="true"><button class="mx-x" aria-label="Close">${ic('x')}</button>${h}</div>`;document.body.append(el);requestAnimationFrame(()=>el.classList.add('on'));
 const close=()=>{el.classList.remove('on');setTimeout(()=>el.remove(),200)};el.querySelector('.mx-x').onclick=close;el.onclick=e=>{if(e.target===el)close()};on&&on(el,close);return close}
function askName(){modal(`<div class="mx-mi">${ic('user')}</div><h2>Welcome in</h2><p>What should other readers call you?</p><form><input id="nm" maxlength="40" placeholder="First name and last initial" autocomplete="given-name" required><button class="mx-b1" type="submit">Continue ${ic('arrow')}</button></form>`,(el,close)=>{const f=el.querySelector('form');setTimeout(()=>f.nm.focus(),80);f.onsubmit=e=>{e.preventDefault();const n=f.nm.value.trim();if(!n)return;S.name=n;save();close();boot();toast('You’re in. Welcome, '+n.split(' ')[0]+'!')}})}
function menu(e){e.stopPropagation();let m=document.querySelector('.mx-menu');if(m){m.remove();return}m=document.createElement('div');m.className='mx-menu';
 m.innerHTML=`<div class="mx-mh">${av(S.name||'You','',1)}<span><b>${esc(S.name||'You')}</b><small>${esc(S.email)}</small></span></div><button data-a="n">${ic('user')}Change name</button><button data-a="o">${ic('out')}Leave preview</button>`;
 document.querySelector('#me').append(m);m.onclick=ev=>{const a=ev.target.closest('button')?.dataset.a;if(a==='n'){m.remove();askName()}if(a==='o'){if(confirm('Leave the preview? Your sample posts and notes in this browser will be cleared.')){localStorage.removeItem(KEY);location.hash='';location.reload()}}};
 setTimeout(()=>document.addEventListener('click',()=>m.remove(),{once:true}),0)}

/* ---------------- posts ---------------- */
const KIND={post:['Post',''],question:['Question','q'],tip:['Tip','tip'],update:['Update','up'],win:['Win','win']};
function postHTML(p){
 const mine=p.by===S.name&&p.mine,ansd=p.k==='question'&&p.c.some(c=>c.ans);
 const tags=[p.k!=='post'?`<span class="mx-tg ${KIND[p.k][1]}">${KIND[p.k][0]}</span>`:'',p.k==='question'?(ansd?`<span class="mx-tg ok">${ic('check')}Answered</span>`:'<span class="mx-tg wt">Waiting</span>'):''].join('');
 return`<article class="mx-post${p.by===M?' mx-au':''}" data-id="${p.id}"><div class="mx-ph">${av(p.by,'',p.mine)}<div><b>${esc(p.by)}${p.by===M?' <em class="mx-au1">Author</em>':''}</b><small>${ago(p.at)}${p.pin?' · Pinned':''}</small></div><div class="mx-tgs">${tags}</div></div>
 <p class="mx-pb">${esc(p.b)}</p>
 ${p.c.length?`<div class="mx-cm">${p.c.map(c=>`<div class="mx-c${c.ans?' ans':''}">${av(c.by,'sm',c.mine)}<div><b>${esc(c.by)}${c.ans?' <em class="mx-au1">Answer</em>':''}<small>${ago(c.at)}</small></b><p>${esc(c.b)}</p></div></div>`).join('')}</div>`:''}
 <div class="mx-pa"><button class="lk${p.liked?' on':''}">${ic('heart')}<span>${p.l+(p.liked?1:0)||''}</span></button><button class="rp">${ic('chat')}<span>Reply</span></button>${mine?'<button class="dl">Delete</button>':''}</div>
 <form class="mx-rf" hidden><input maxlength="1000" placeholder="Write a reply…"><button aria-label="Send">${ic('send')}</button></form></article>`}
function wire(root,rerender){root.querySelectorAll('.mx-post').forEach(a=>{const p=S.posts.find(x=>x.id==a.dataset.id);
 a.querySelector('.lk').onclick=()=>{p.liked=!p.liked;save();rerender()};
 a.querySelector('.rp').onclick=()=>{const f=a.querySelector('.mx-rf');f.hidden=!f.hidden;if(!f.hidden)f.querySelector('input').focus()};
 const d=a.querySelector('.dl');if(d)d.onclick=()=>{if(confirm('Delete this post?')){S.posts=S.posts.filter(x=>x!==p);save();rerender()}};
 a.querySelector('.mx-rf').onsubmit=e=>{e.preventDefault();const v=e.target.querySelector('input').value.trim();if(!v)return;p.c.push({id:++S.nid,by:S.name,b:v,at:Date.now(),mine:true});save();rerender()}})}
function composer(kinds,ph){return`<form class="mx-cmp">${av(S.name,'',1)}<div><textarea rows="2" maxlength="2000" placeholder="${esc(ph)}"></textarea><div class="mx-cb"><div class="mx-ks">${kinds.map(([k,t],i)=>`<button type="button" class="mx-ch${i?'':' on'}" data-k="${k}">${esc(t)}</button>`).join('')}</div><button class="mx-b1 sm" type="submit">Post</button></div></div></form>`}
function wireComposer(root,after){const f=root.querySelector('.mx-cmp');if(!f)return;let k=f.querySelector('.mx-ch').dataset.k;
 f.querySelectorAll('.mx-ch').forEach(b=>b.onclick=()=>{k=b.dataset.k;f.querySelectorAll('.mx-ch').forEach(x=>x.classList.toggle('on',x===b))});
 f.onsubmit=e=>{e.preventDefault();const v=f.querySelector('textarea').value.trim();if(!v)return;S.posts.unshift({id:++S.nid,k,by:S.name,b:v,at:Date.now(),l:0,c:[],mine:true});save();toast(k==='question'?'Question sent to Manuel':'Posted');after()}}
const sorted=f=>S.posts.filter(f).sort((a,b)=>(b.pin-a.pin)||b.at-a.at);

/* ---------------- views ---------------- */
let filt='all';
function weekIdx(){return Math.min(C.learn.length-1,Math.floor((Date.now()-S.joined)/(7*D)))}
function home(el){feed(el)}
function feed(el){
 const first=(S.name||'').split(' ')[0];
 const F=[['all','All'],['question','Questions'],['win','Wins']];
 el.innerHTML=` ${composer([['post','Post'],['win','Win'],['question','Question']],'Share something with other readers…')}
 <div class="mx-chips">${F.map(([k,t])=>`<button class="mx-ch${filt===k?' on':''}" data-f="${k}">${t}</button>`).join('')}</div>
 <div class="mx-list">${sorted(p=>filt==='all'||p.k===filt).map(postHTML).join('')||'<div class="mx-empty">Nothing here yet.</div>'}</div>`;
 el.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{filt=b.dataset.f;go('home',true)});wireComposer(el,()=>go('home',true));wire(el,()=>go('home',true))}
function ask(el){
 const qs=sorted(p=>p.k==='question'),mine=qs.filter(p=>p.mine);
 el.innerHTML=` <form class="mx-card mx-af"><div class="mx-afh">${av(M)}<div><b>Your question for Manuel</b><small>${slug==='the-tax-perspective'?'General guidance only. Never share your SSN or account numbers.':'Keep private details private.'}</small></div></div><textarea rows="3" maxlength="1500" placeholder="Type your question…" required></textarea><div class="mx-cb"><small class="mx-mut">Visible to members of this community</small><button class="mx-b1 sm" type="submit">Send question</button></div></form>
 ${mine.length?`<h2 class="mx-h2">Your questions</h2><div class="mx-list">${mine.map(postHTML).join('')}</div>`:''}
 <h2 class="mx-h2">Answered questions</h2><div class="mx-list">${qs.filter(p=>!p.mine&&p.c.some(c=>c.ans)).map(postHTML).join('')}</div>
 <h2 class="mx-h2">Waiting for an answer</h2><div class="mx-list">${qs.filter(p=>!p.mine&&!p.c.some(c=>c.ans)).map(postHTML).join('')||'<div class="mx-empty">All caught up.</div>'}</div>`;
 const f=el.querySelector('.mx-af');f.onsubmit=e=>{e.preventDefault();const v=f.querySelector('textarea').value.trim();if(!v)return;S.posts.unshift({id:++S.nid,k:'question',by:S.name,b:v,at:Date.now(),l:0,c:[],mine:true});save();toast('Question sent to Manuel');go('ask',true)};
 wire(el,()=>go('ask',true))}
function learn(el){
 const wk=weekIdx();
 el.innerHTML=`<div class="mx-vh"><h1>${esc(C.learnName)}</h1></div>
 <div class="mx-prog"><b>${Object.keys(S.done).length} of ${C.learn.length} done</b><i><em style="width:${Object.keys(S.done).length/C.learn.length*100}%"></em></i></div>
 <div class="mx-lessons">${C.learn.map((L,i)=>{const lock=i>wk+1,dn=S.done[i];return`<div class="mx-ls${dn?' dn':''}${lock?' lk':''}${i===wk?' now':''}"><div class="mx-lsn">${dn?ic('check'):lock?ic('lock'):i+1}</div><div class="mx-lsb"><span class="mx-k">Week ${i+1}${i===wk?' · This week':''} · Chapter ${L[3]}</span><h3>${esc(L[0])}</h3>${lock?`<p class="mx-mut">Opens in week ${i+1}.</p>`:`<p>${esc(L[1])}</p><div class="mx-act"><b>Do this:</b> ${esc(L[2])}</div><button class="mx-b2 sm" data-d="${i}">${dn?ic('check')+'Done':'Mark as done'}</button>`}</div></div>`}).join('')}</div>`;
 el.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>{const i=b.dataset.d;if(S.done[i])delete S.done[i];else{S.done[i]=Date.now();toast('Nice work!')}save();go('learn',true)})}
function book(el){
 const T=slug==='the-tax-perspective',Q=(window.CM_QUIZ||{})[slug]||[];S.quiz=S.quiz||{};
 const upto=S.upto||0,qn=n=>Q.filter(q=>q[0]===n).length;
 const opts=C.chapters.map(ch=>`<option value="${ch[0]}"${ch[0]===upto?' selected':''}>Chapter ${ch[0]}: ${esc(ch[1])}</option>`).join('');
 el.innerHTML=`<div class="mx-card mx-qz"><div class="mx-qzt"><span class="mx-ti">${ic('trophy')}</span><div><b>Quiz yourself</b><small>Pick how far you’ve read. The quiz only covers those chapters.</small></div></div>
 <div class="mx-qzr"><label class="mx-sel"><span>I’ve read up to</span><select id="upto"><option value="0"${upto?'':' selected'}>Choose a chapter</option>${opts}</select></label><button class="mx-b1" id="qgo"${upto?'':' disabled'}>Start quiz ${ic('arrow')}</button></div>
 ${S.quiz.all?`<small class="mx-mut">Last score: ${S.quiz.all}</small>`:''}</div>
 <h2 class="mx-h2">Quiz by chapter</h2>
 <div class="mx-chs">${C.chapters.map(ch=>{const n=ch[0],r=n<=upto,sc=S.quiz['c'+n];return`<div class="mx-chp${r?' rd':''}"><div class="mx-chn">${r?ic('check'):n}</div><div class="mx-chb"><span class="mx-k">Chapter ${n}</span><b>${esc(ch[1])}</b>${T?`<small>${esc(ch[2])}</small>`:''}
 <div class="mx-cha">${qn(n)?`<button class="mx-qb${sc?' ok':''}" data-q="${n}">${ic(sc?'check':'trophy')}${sc?'Quiz '+sc+' · Retake':'Take quiz'}</button>`:''}</div></div></div>`}).join('')}</div>
 `;
 const sel=el.querySelector('#upto');sel.onchange=()=>{const v=+sel.value;S.upto=v;S.read={};for(let i=1;i<=v;i++)S.read[i]=Date.now();save();go('book',true)};
 el.querySelector('#qgo').onclick=()=>{const pool=shuffle(Q.filter(q=>q[0]<=S.upto)).slice(0,10);quiz(pool,`Chapters 1–${S.upto}`,'all')};
 el.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>{const n=+b.dataset.q;quiz(Q.filter(q=>q[0]===n),`Chapter ${n}`,'c'+n)});
 el.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>journal(+b.dataset.j))}
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function quiz(qs,label,key){if(!qs.length)return;let i=0,score=0;
 modal('<div class="mx-qm"></div>',(el,close)=>{el.querySelector('.mx-mc').classList.add('wide');const box=el.querySelector('.mx-qm');
  const show=()=>{const q=qs[i],order=shuffle(q[2].map((t,k)=>[t,k]));
   box.innerHTML=`<div class="mx-qh"><span class="mx-k">${esc(label)}</span><span class="mx-qc">${i+1} / ${qs.length}</span></div><div class="mx-qbar"><em style="width:${i/qs.length*100}%"></em></div>
   <h2>${esc(q[1])}</h2><div class="mx-ops">${order.map(([t,k])=>`<button class="mx-op" data-k="${k}"><span>${esc(t)}</span></button>`).join('')}</div><div class="mx-ex" hidden></div>`;
   box.querySelectorAll('.mx-op').forEach(b=>b.onclick=()=>{const k=+b.dataset.k,ok=k===q[3];if(ok)score++;
    box.querySelectorAll('.mx-op').forEach(x=>{x.disabled=true;if(+x.dataset.k===q[3])x.classList.add('ok')});if(!ok)b.classList.add('no');
    const ex=box.querySelector('.mx-ex');ex.hidden=false;ex.innerHTML=`<b class="${ok?'ok':'no'}">${ok?'Correct!':'Not quite.'}</b><p>${esc(q[4])}</p><button class="mx-b1" id="qn">${i+1<qs.length?'Next question':'See my score'} ${ic('arrow')}</button>`;
    ex.querySelector('#qn').onclick=()=>{i++;i<qs.length?show():end()};ex.scrollIntoView({block:'nearest',behavior:'smooth'})})};
  const end=()=>{const pct=Math.round(score/qs.length*100);S.quiz[key]=score+'/'+qs.length;save();
   box.innerHTML=`<div class="mx-qend"><div class="mx-ring" style="--p:${pct}"><b>${score}/${qs.length}</b></div><h2>${pct===100?'Perfect score!':pct>=60?'Nice work!':'Keep going!'}</h2><p>${pct===100?'You know this part of the book well.':pct>=60?'You’ve got most of it. Review the ones you missed.':'Reread the chapter and try again.'}</p><div class="mx-qea"><button class="mx-b2" id="qr">Try again</button><button class="mx-b1" id="qd">Done</button></div></div>`;
   box.querySelector('#qr').onclick=()=>{i=0;score=0;qs=shuffle(qs);show()};box.querySelector('#qd').onclick=()=>{close();go('book',true)}};
  show()})}
function journal(n){const ch=C.chapters.find(c=>c[0]===n);
 modal(`<span class="mx-k">Chapter ${n} · Check Yourself</span><h2>${esc(ch[1])}</h2><p class="mx-mut">${ic('lock')} Private. Only you can see your answers.</p><form class="mx-jf">${ch[2].map((q,i)=>`<label>${esc(q)}</label><textarea rows="3" data-k="${n}-${i}">${esc(S.notes[n+'-'+i]||'')}</textarea>`).join('')}<button class="mx-b1" type="submit">Save answers</button></form>`,(el,close)=>{
  el.querySelector('.mx-mc').classList.add('wide');el.querySelector('form').onsubmit=e=>{e.preventDefault();el.querySelectorAll('textarea').forEach(t=>S.notes[t.dataset.k]=t.value.trim());save();close();toast('Saved to your journal');go(view,true)}})}
function events(el){
 el.innerHTML=`<div class="mx-vh"><h1>Live sessions</h1></div>
 <div class="mx-list">${C.events.map((e,i)=>`<div class="mx-card mx-evr">${dateBox(e[2])}<div class="mx-evb"><h3>${esc(e[0])}</h3><p>${esc(e[1])}</p><small class="mx-mut">${ic('video')}Online · about 45 minutes · hosted by Manuel R. Aragon</small></div><button class="mx-b${S.rsvp[i]?'2':'1'} sm" data-r="${i}">${S.rsvp[i]?ic('check')+'Going':'Save my seat'}</button></div>`).join('')}</div>
 <div class="mx-card mx-rec"><span class="mx-k">${ic('video')}Recordings</span><p>Recordings of past sessions will appear here after each live session.</p></div>`;
 el.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{const i=b.dataset.r;if(S.rsvp[i])delete S.rsvp[i];else{S.rsvp[i]=1;toast('Seat saved. We’ll remind you by email.')}save();go('events',true)})}
function members(el){
 const all=[[M,'Author','Host of this community'],[S.name+' (you)','',S.email.includes('@')?'Member':'Member'],...C.members];
 el.innerHTML=`<div class="mx-vh"><h1>Members</h1></div>
 <div class="mx-mem">${all.map(([n,a,b],i)=>`<div class="mx-card mx-mb">${av(n.replace(' (you)',''),'lg',i===1)}<b>${esc(n)}</b><small>${esc(a||'')}</small><span>${esc(b)}</span>${i===0?'<em class="mx-tg au">Author</em>':''}</div>`).join('')}</div>`}

function drawer(e){e&&e.stopPropagation();const T=slug==='the-tax-perspective';
 const it=(v,i,t,s)=>`<button class="mx-di" data-dv="${v}"><span class="mx-dic">${ic(i)}</span><span><b>${t}</b>${s?`<small>${s}</small>`:''}</span></button>`;
 const el=document.createElement('div');el.className='mx-dr';
 el.innerHTML=`<div class="mx-drp" role="dialog" aria-modal="true" aria-label="More"><div class="mx-drh"><b>More</b><button class="mx-x" aria-label="Close">${ic('x')}</button></div>
 <div class="mx-dme">${av(S.name||'You','lg',1)}<div><b>${esc(S.name||'You')}</b><small>${esc(S.email)}</small></div><button class="mx-b2 sm" data-a="name">Edit</button></div>
 <div class="mx-dg">${it('members','people','Members',(C.members.length+2)+' readers')}${T?it('calendar','cal','Tax calendar','Key dates for the year'):it('journalv','pen','My journal','Check Yourself answers')}${it('rules','check','Community rules','')}</div>
 <div class="mx-dg"><a class="mx-di" href="${AMZ}" target="_blank" rel="noopener"><span class="mx-dic">${ic('book')}</span><span><b>Get the book</b><small>On Amazon</small></span></a><a class="mx-di" href="/"><span class="mx-dic">${ic('home')}</span><span><b>Manuel R. Aragon</b><small>Main site</small></span></a></div>
 <div class="mx-dg"><button class="mx-di" data-a="out"><span class="mx-dic">${ic('out')}</span><span><b>Leave</b></span></button></div></div>`;
 document.body.append(el);document.body.style.overflow='hidden';requestAnimationFrame(()=>el.classList.add('on'));
 const close=()=>{el.classList.remove('on');document.body.style.overflow='';setTimeout(()=>el.remove(),250)};
 el.onclick=ev=>{if(ev.target===el)return close();const x=ev.target.closest('.mx-x');if(x)return close();const d=ev.target.closest('[data-dv]');if(d){close();go(d.dataset.dv)}
  const a=ev.target.closest('[data-a]')?.dataset.a;if(a==='name'){close();askName()}if(a==='out'&&confirm('Leave the community? Your notes and progress in this browser will be cleared.')){localStorage.removeItem(KEY);location.hash='';location.reload()}};
 document.addEventListener('keydown',function k(ev){if(ev.key==='Escape'){close();document.removeEventListener('keydown',k)}})}
function calendar(el){el.innerHTML=`<div class="mx-vh"><h1>${esc(C.extra.title)}</h1></div><div class="mx-card mx-cal">${C.extra.rows.map(([d,t])=>`<div><b>${d}</b><span>${esc(t)}</span></div>`).join('')}<small class="mx-mut">${esc(C.extra.note)}</small></div>`}
function journalv(el){el.innerHTML=`<div class="mx-vh"><h1>My journal</h1></div><p class="mx-mut mx-jn">${ic('lock')}Private. Only you can see your answers.</p>
 <div class="mx-chs">${C.chapters.map(ch=>{const n=ch[0],st=ch[2].filter((q,i)=>S.notes[n+'-'+i]).length;return`<button class="mx-chp mx-jc" data-j="${n}"><div class="mx-chn">${st===ch[2].length?ic('check'):n}</div><div class="mx-chb"><span class="mx-k">Chapter ${n}</span><b>${esc(ch[1])}</b><small>${st} of ${ch[2].length} answered</small></div></button>`}).join('')}</div>`;
 el.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>journal(+b.dataset.j))}
function rules(el){el.innerHTML=`<div class="mx-vh"><h1>Community rules</h1></div><div class="mx-card mx-rl">${RULES.map((r,i)=>`<div><span>${i+1}</span><b>${esc(r)}</b></div>`).join('')}</div>`}

/* ---------------- start ---------------- */
if(S&&S.email)document.addEventListener('DOMContentLoaded',()=>{},{once:true});
})();
