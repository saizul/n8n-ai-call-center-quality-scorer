"""Custom web UI for project M (AI Call Center Quality Scorer).
Served by the n8n main workflow through Respond to Webhook. Apple-like light glass, responsive, no emoji/icons on buttons."""
import json as _json
from ui_b import page

N8N = "https://n8n.saizul.com"
API = N8N + "/webhook/call-quality-scorer-api"
REPO = "https://github.com/saizul/n8n-ai-call-center-quality-scorer"

# weight, critical, name, what to look for
CARDS = {
    "support": ("Customer support", [
        (10, 0, "Greeting and introduction", "Agent greets the customer and says a name or the company"),
        (15, 1, "Customer check", "Agent confirms who is calling, or the order or account, before giving details"),
        (15, 0, "Understands the problem", "Agent asks questions or repeats the problem in own words"),
        (10, 0, "Empathy", "Agent says sorry or shows understanding for the trouble"),
        (20, 0, "Clear solution", "Agent explains what will be done about the problem"),
        (10, 0, "Next step and time", "Agent says what happens next and when"),
        (10, 1, "Polite tone", "Agent stays polite, with no blame and no rude words"),
        (10, 0, "Closing", "Agent asks if anything else is needed and closes politely"),
    ]),
    "sales": ("Sales call", [
        (10, 0, "Opening", "Agent introduces the company and asks if it is a good time"),
        (20, 0, "Finds the need", "Agent asks open questions about the customer's need before pitching"),
        (15, 0, "Fits the offer to the need", "Agent links the offer to something the customer said"),
        (15, 1, "Honest price", "Agent states the price or the conditions clearly and hides nothing"),
        (15, 0, "Handles the objection", "Agent answers a doubt calmly and does not push"),
        (15, 0, "Clear next step", "Agent agrees on a concrete next step with a day or time"),
        (10, 0, "Polite closing", "Agent thanks the customer and closes politely"),
    ]),
    "complaint": ("Complaint call", [
        (10, 0, "Greeting and introduction", "Agent greets the customer and says a name or the company"),
        (20, 0, "Lets the customer speak", "Agent listens and does not cut off or argue"),
        (15, 0, "Apology", "Agent says sorry for the trouble without blaming the customer"),
        (15, 1, "Customer check", "Agent confirms the order or the account before giving details"),
        (20, 0, "Solution or escalation", "Agent offers a fix, or passes the case to a senior person"),
        (10, 0, "Promise with a time", "Agent gives a clear time for the answer or the fix"),
        (10, 1, "Polite tone", "Agent stays polite, with no blame and no rude words"),
    ]),
}

SAMPLES = [
    {"label": "Good support call (English)", "card": "support", "text": """Agent: Good morning, thank you for calling Meghna Mart, this is Nadia. How can I help you?
Customer: Hi, my parcel was supposed to come on Monday and it is still not here.
Agent: I am sorry about that, waiting without any news is frustrating. May I have your order number and the name on the order, please?
Customer: It is 48213, the name is Rahim. My number is 01700-000000.
Agent: Thank you, Rahim. So order 48213 was due on Monday and nobody has called you, is that right?
Customer: Yes, exactly.
Agent: I can see that the parcel is at the Uttara hub because the rider could not find the address. Could you tell me a landmark near your building?
Customer: It is behind the central mosque. You can also mail me at rahim@example.com.
Agent: Perfect, I have added the landmark. The parcel will go out for delivery tomorrow before 2 pm, and I will send you an SMS when the rider starts.
Customer: Okay, that works for me.
Agent: Is there anything else I can help you with today?
Customer: No, that is all. Thanks.
Agent: Thank you for your patience, Rahim. Have a nice day."""},
    {"label": "Bad call (English)", "card": "complaint", "text": """Agent: Yes, what is it?
Customer: I was charged twice for one order. Tk 1,850 was taken two times from my card.
Agent: That is not possible. You probably clicked twice.
Customer: I did not. I have both messages from the bank here.
Agent: Look, I have many calls waiting. Give me the card number.
Customer: It is 4111 1111 1111 1111.
Agent: And tell me the OTP you got on your phone.
Customer: Why do you need the OTP? I am not comfortable with that.
Agent: If you do not want to cooperate then I cannot help you.
Customer: This is very rude. I want to speak to your manager.
Agent: The manager is busy. Send an email or something.
Customer: Then I will complain to the consumer rights office.
Agent: Do whatever you want. Bye."""},
    {"label": "Bangla support call", "card": "support", "text": """এজেন্ট: আসসালামু আলাইকুম, পদ্মা নেট থেকে তানিয়া বলছি। কীভাবে সাহায্য করতে পারি?
গ্রাহক: আমার বাসায় সকাল থেকে ইন্টারনেট নেই। অফিসের কাজ করতে পারছি না।
এজেন্ট: খুবই দুঃখিত, কাজের সময় এমন হলে অনেক সমস্যা হয়। আপনার ইউজার আইডিটা একটু বলবেন?
গ্রাহক: আইডি PN2207। আমার নম্বর ০১৭০০-০০০০০০।
এজেন্ট: ধন্যবাদ। রাউটারে কি লাল বাতি জ্বলছে?
গ্রাহক: হ্যাঁ, লাল বাতি জ্বলছে।
এজেন্ট: তাহলে বাইরের লাইনে সমস্যা। আমি এখনই টেকনিশিয়ান টিমকে জানাচ্ছি, আজ বিকেল ৫টার মধ্যে লোক যাবে।
গ্রাহক: আচ্ছা, ঠিক আছে। কিন্তু দেরি হলে?
এজেন্ট: দেরি হলে আমি নিজে আপনাকে ফোন করে জানাব।
গ্রাহক: ঠিক আছে, ধন্যবাদ।
এজেন্ট: আপনাকেও ধন্যবাদ। ভালো থাকবেন।"""},
    {"label": "Mixed call (Banglish)", "card": "complaint", "text": """Agent: Hello, Shapla Fashion theke Imran bolchi.
Customer: Bhai ami ekta blue shirt order korechilam, kintu black ta peyechi.
Agent: Order number ta bolben?
Customer: 7731. Ami refund chai, ar wait korte parbo na.
Agent: Refund to hobe na, exchange korte paren.
Customer: Keno hobe na? Vul to apnader.
Agent: Policy te nei. Shirt ta ferot pathan, tarpor dekhbo.
Customer: Kobe thik shirt pabo?
Agent: Eta ekhon bolte parchi na. Warehouse e kotha bole janabo.
Customer: Thik ache, taratari janaben please.
Agent: Ji, dhonnobad."""},
    {"label": "Sales call (English)", "card": "sales", "text": """Agent: Good afternoon, this is Farhan from Karnaphuli Software. Is this a good time for two minutes?
Customer: Yes, but please be quick.
Agent: Sure. How do you keep track of stock in your two shops at the moment?
Customer: In a notebook and an Excel file. They never match at the end of the month.
Agent: Our system updates both shops from one screen, so the month-end count would match the sales.
Customer: Sounds useful, but my staff are not good with computers.
Agent: That is a common worry. The sales screen has only four buttons, and we train your staff in your shop for one day.
Customer: And the price?
Agent: It is Tk 2,000 a month for two shops. The training day is Tk 3,000, paid once. There is no other fee.
Customer: Let me think about it.
Agent: Of course. Shall I show you a demo on Sunday at 11 am, so you can decide after that?
Customer: Sunday is fine.
Agent: Great, thank you for your time. I will send the invitation today."""},
]

EXTRA_CSS = r"""
#out{min-width:0}.card,.tbl{min-width:0;max-width:100%}
textarea{min-height:250px;font-size:13.5px}
.samples{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0 14px}
.fict{margin:0 0 14px;padding:12px 16px;border-radius:14px;background:#fff8e6;border:1px solid #f3d995;color:#6b4e00;font-size:13px;line-height:1.55}
.fb{margin:0 0 12px;padding:10px 14px;border-radius:14px;background:#f1efff;border:1px solid #d9d4fb;color:#3d379b;font-size:13px}
details.sc{margin-top:14px}details.sc summary{cursor:pointer;font-weight:650;color:var(--ink);font-size:13px}
.it{border:1px solid var(--line);background:#fff;border-radius:14px;padding:9px 10px;margin-top:8px}
.it input{padding:7px 9px;font-size:13px;border-radius:9px}.it .r1{display:grid;grid-template-columns:minmax(0,1fr) 62px;gap:6px}.it .lk{margin-top:6px;color:var(--ink2);font-size:12.5px}
.it .r2{display:flex;justify-content:space-between;align-items:center;margin-top:6px;font-size:12px}.it .r2 label{margin:0;font-weight:500;font-size:12px;display:flex;gap:6px;align-items:center}.it .r2 input{width:auto;margin:0}
.it .r2 button{padding:4px 9px;font-size:11.5px;border-radius:8px}
.head{display:grid;grid-template-columns:auto minmax(0,1fr);gap:22px;align-items:center}
@media(max-width:620px){.head{grid-template-columns:1fr;justify-items:center;text-align:center}}
.dial{position:relative;width:148px;height:148px}.dial b{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:38px;letter-spacing:-.03em;color:var(--ink);line-height:1}.dial b small{font-size:11px;font-weight:600;color:var(--mute);letter-spacing:.02em;margin-top:5px}
.st{display:inline-block;padding:7px 14px;border-radius:999px;color:#fff;font-weight:650;font-size:13px}
.talk{display:flex;height:26px;border-radius:9px;overflow:hidden;font-size:11.5px;font-weight:650;color:#fff;margin-top:6px}.talk div{display:flex;align-items:center;justify-content:center;min-width:36px}
.item{border-top:1px solid #eef2f7;padding:13px 0}.item:first-of-type{border-top:0;padding-top:4px}
.item .t{display:flex;justify-content:space-between;gap:10px;align-items:flex-start;flex-wrap:wrap}.item .n{font-weight:650;color:var(--ink);font-size:14.5px}.item .n small{font-weight:500;color:var(--mute);font-size:12px;margin-left:6px}
.seg{display:inline-flex;border:1px solid #d5ddea;border-radius:11px;overflow:hidden;flex:none}.seg button{border:0;border-radius:0;padding:6px 10px;font-size:12px;background:#fff;color:#7888a0;border-left:1px solid #e6ebf3}.seg button:first-child{border-left:0}.seg button:hover{transform:none;background:#f5f8fd}
.seg button.on.yes{background:#1f9d55;color:#fff}.seg button.on.partly{background:#c27c0e;color:#fff}.seg button.on.no{background:#d93a3f;color:#fff}.seg button.on.na{background:#5b6b80;color:#fff}
.q{display:block;width:100%;text-align:left;margin-top:8px;padding:9px 12px;border-radius:12px;background:#f6f9ff;border:1px solid #dfe8fb;font-size:13px;font-weight:500;line-height:1.5;color:var(--ink2);overflow-wrap:anywhere}.q b{color:var(--blue);font-weight:650}
.rv{margin-top:8px;padding:9px 12px;border-radius:12px;background:#fff6e4;border:1px solid #f3dca6;font-size:13px;color:#7a5200}
.al{margin:8px 0 0;padding:11px 14px;border-radius:13px;background:#fff1f1;border:1px solid #f5c2c4;color:#8d1f25;font-size:13.5px;line-height:1.5}
.tr{max-height:560px;overflow-y:auto;padding:4px 6px 4px 0;display:flex;flex-direction:column;gap:8px}
.tn{max-width:86%;padding:9px 13px;border-radius:16px;font-size:13.5px;line-height:1.5;overflow-wrap:anywhere;transition:box-shadow .25s}.tn small{display:block;font-size:11px;font-weight:650;opacity:.72;margin-bottom:2px}
.tn.a{align-self:flex-end;background:#e4efff;color:#12305c;border-bottom-right-radius:5px}.tn.c{align-self:flex-start;background:#f3f5f9;color:var(--ink);border-bottom-left-radius:5px}.tn.hit{box-shadow:0 0 0 3px #ffcc4d}
.tn mark{background:#2b3a52;color:#fff;border-radius:5px;padding:0 5px;font-size:12px}
.co{padding:11px 0;border-top:1px solid #eef2f7;font-size:14px;line-height:1.55}.co:first-of-type{border-top:0}.co .say{display:block;margin-top:5px;padding:8px 12px;border-left:3px solid var(--violet);background:#f7f6ff;border-radius:0 10px 10px 0;font-size:13.5px}
.json{font:500 11.5px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere;background:#f6f9ff;border:1px solid #dfe8fb;border-radius:14px;padding:12px;margin:8px 0 0;max-height:320px;overflow:auto}
"""

BODY = r"""<div class="wrap">
<div class="top"><span class="kick">LIVE n8n DEMO · 4 CONNECTED WORKFLOWS</span><span class="brand">by <a href="https://saizul.com/" target="_blank" rel="noopener">Saizul Amin</a></span></div>
<h1>AI Call Center Quality Scorer</h1>
<p class="lead">Paste a call transcript in English, Bangla or Banglish and check it against your own scorecard. The AI has to prove every verdict with a quote. Code checks that the quote is really in the call, calculates the score and leaves the rest to you.</p>
<p class="bn">কলের লেখা রূপ দিন, নিজের স্কোরকার্ড বাছুন। AI প্রতিটি রায়ের পক্ষে কলের হুবহু উদ্ধৃতি দেয়, কোড সেটা মিলিয়ে নম্বর হিসাব করে। প্রমাণ না থাকলে বিষয়টি মানুষের জন্য রাখা হয়।</p>
<div class="fict"><b>A draft for a human reviewer, not a decision about a person.</b> Do not use this score alone for pay, warnings or hiring. All sample calls and companies are fictional. Paste made-up or anonymised text only: names are not removed.</div>
<div class="flow"><span>Transcript</span><i>→</i><span>SW1 · Mask numbers, split turns, talk share (code)</span><i>→</i><span class="ai">SW2 · Verdict + quote (AI)</span><i>→</i><span>Check quote, score (code)</span><i>→</i><span class="ai">SW3 · Coaching + tasks (AI, checked)</span><i>→</i><span>Your review</span></div>
<div class="grid">
<div class="glass panel">
<label for="text">Call transcript</label><textarea id="text" maxlength="5000" placeholder="Agent: Good morning, this is ...&#10;Customer: Hi, I have a problem with ..."></textarea>
<div class="hint">Start each line with Agent: or Customer: (এজেন্ট: / গ্রাহক: also work). Up to 5,000 characters. Phone, card and email are masked before the AI reads the text.</div>
<div class="samples" id="samples"></div>
<div class="row2"><div><label for="card">Scorecard</label><select id="card"></select></div>
<div><label for="lang">Notes in</label><select id="lang"><option>English</option><option>Bangla</option></select></div></div>
<details class="sc"><summary id="scsum">Edit the scorecard</summary><div id="items"></div><div class="btns"><button class="sm" id="add">Add an item</button><button class="sm" id="reset">Reset</button></div></details>
<div class="btns"><button id="go" class="primary">Score the call</button><button id="clear">Clear</button></div>
</div>
<div id="out"><div class="glass empty"><b>The score, the evidence and the coaching notes appear here</b>Pick a sample call or paste your own, then press Score the call.</div></div>
</div>
__FOOT__
</div>"""

JS = r"""
const API = '__API__';
const SAMPLES = __SAMPLES__, CARDS = __CARDS__;
let items = [], cardKey = 'support', R = null, V = [];
$('#card').innerHTML = Object.keys(CARDS).map(k => '<option value="' + k + '">' + esc(CARDS[k].name) + '</option>').join('');
function loadCard(k){ cardKey = k; $('#card').value = k; items = JSON.parse(JSON.stringify(CARDS[k].items)); drawItems(); }
function sum(){ $('#scsum').textContent = 'Edit the scorecard (' + items.length + ' items, weight ' + items.reduce((a, i) => a + (+i.weight || 0), 0) + ')'; }
function drawItems(){
  $('#items').innerHTML = items.map((it, i) => '<div class="it" data-i="' + i + '"><div class="r1"><input data-k="name" aria-label="Item name" maxlength="60" value="' + esc(it.name) + '"><input data-k="weight" aria-label="Weight" type="number" min="1" max="100" value="' + esc(it.weight) + '"></div><input class="lk" data-k="look" aria-label="What to look for" maxlength="160" value="' + esc(it.look) + '"><div class="r2"><label><input type="checkbox" data-k="critical"' + (it.critical ? ' checked' : '') + '>Critical item</label><button data-del="1">Remove</button></div></div>').join(''); sum(); }
$('#items').addEventListener('input', e => { const b = e.target.closest('.it'), k = e.target.dataset.k; if (!b || !k) return; items[+b.dataset.i][k] = k === 'critical' ? e.target.checked : k === 'weight' ? Number(e.target.value) : e.target.value; sum(); });
$('#items').addEventListener('click', e => { if (e.target.dataset.del) { items.splice(+e.target.closest('.it').dataset.i, 1); drawItems(); } });
$('#add').onclick = () => { if (items.length < 12) { items.push({ name: 'New item', look: 'What should the agent do?', weight: 10, critical: false }); drawItems(); } };
$('#reset').onclick = () => loadCard(cardKey); $('#card').onchange = e => loadCard(e.target.value); loadCard('support');
$('#samples').innerHTML = SAMPLES.map((s, i) => '<button class="sm" data-i="' + i + '">' + esc(s.label) + '</button>').join('');
function useSample(i){ $('#text').value = SAMPLES[i].text; loadCard(SAMPLES[i].card); }
document.querySelectorAll('#samples button').forEach(b => b.onclick = () => useSample(+b.dataset.i));
$('#clear').onclick = () => { $('#text').value = ''; };
$('#go').onclick = async () => {
  const btn = $('#go'); if (!$('#text').value.trim()) useSample(0);
  btn.disabled = true; btn.textContent = 'Working…';
  const timer = runSteps(['SW1 · Masking phone, card and email', 'SW1 · Splitting turns, counting words', 'SW2 · Looking for evidence', 'SW2 · Checking every quote in code', 'SW3 · Writing coaching notes', 'SW3 · Listing follow-up tasks']);
  try { const j = await callApi(API, { transcript: $('#text').value, items, lang: $('#lang').value }); clearInterval(timer); render(j.result || j); }
  catch (e) { clearInterval(timer); $('#out').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; }
  btn.disabled = false; btn.textContent = 'Score the call';
};
const PT = { yes: 1, partly: .5, no: 0 }, NAME = { yes: 'Yes', partly: 'Partly', no: 'No', na: 'N/A' };
// the same formula as in sub-workflow 2, so a changed verdict updates the score in the browser
function calc(){
  let w = 0, got = 0, open = 0, na = 0, tot = 0; R.items.forEach((it, i) => { const v = V[i]; if (v === 'na') { na += it.weight; return; } tot += it.weight; if (v in PT) { w += it.weight; got += it.weight * PT[v]; } else open += it.weight; });
  const cover = tot ? Math.round(100 * w / tot) : 0, score = tot && w / tot >= .5 ? Math.round(100 * got / w) : null;
  return { score, cover, low: tot ? Math.round(100 * got / tot) : 0, high: tot ? Math.round(100 * (got + open) / tot) : 0, left: V.filter(v => !v).length, crit: R.items.filter((it, i) => it.critical && V[i] === 'no').map(i => i.name) };
}
const band = c => c.score === null ? ['Not enough evidence for a score', '#5b6b80'] : c.crit.length ? ['Critical item missed, check first', '#d93a3f'] : c.low >= 85 ? ['Strong call', '#1f9d55'] : c.low >= 70 ? ['Good call', '#2f8f6b'] : c.score >= 70 ? ['Open items decide', '#c27c0e'] : c.score >= 50 ? ['Coaching useful', '#c27c0e'] : ['Weak call, check first', '#d93a3f'];
function dial(c, col){ const r = 62, l = 2 * Math.PI * r, p = (c.score || 0) / 100; return '<svg viewBox="0 0 148 148" width="148" height="148"><circle cx="74" cy="74" r="62" fill="none" stroke="#e9eef6" stroke-width="13"/>' + (p ? '<circle cx="74" cy="74" r="62" fill="none" stroke="' + col + '" stroke-width="13" stroke-linecap="round" stroke-dasharray="' + l * p + ' ' + l + '" transform="rotate(-90 74 74)"/>' : '') + '</svg>'; }
const mk = s => esc(s).replace(/\[(phone|card|email|code|number)\]/g, '<mark>$1 masked</mark>');
function head(){
  const c = calc(), b = band(c), m = R.metrics, edited = V.some((v, i) => v !== R.items[i].verdict);
  return '<div class="head"><div class="dial">' + dial(c, b[1]) + '<b>' + (c.score === null ? 'n/a' : c.score) + '<small>' + (edited ? 'reviewer score' : 'draft of 100') + '</small></b></div><div style="min-width:0;width:100%"><span class="st" style="background:' + b[1] + '">' + esc(b[0]) + '</span>' +
    '<p style="margin:10px 0 6px;font-size:14px;line-height:1.55">' + (c.left ? '<b>' + c.left + ' item' + (c.left > 1 ? 's' : '') + ' without proof wait for you.</b> With all of them open, the score can end between ' + c.low + ' and ' + c.high + '. ' : 'Every item has a verdict. ') + 'Evidence covers ' + c.cover + '% of the weight.</p>' +
    '<div class="small muted">Talk share by words</div><div class="talk"><div style="flex:' + m.agent_share + ';background:#0a84ff">Agent ' + m.agent_share + '%</div><div style="flex:' + m.customer_share + ';background:#8494ab">Customer ' + m.customer_share + '%</div></div>' +
    '<p style="margin:9px 0 0">' + [m.turns + ' turns', m.words + ' words', m.agent_questions + ' agent question' + (m.agent_questions === 1 ? '' : 's'), 'longest agent turn ' + m.longest_agent_turn + ' words'].concat(R.masked.total ? [R.masked.total + ' number' + (R.masked.total > 1 ? 's' : '') + ' or email masked'] : []).map(x => '<span class="chip neu">' + esc(x) + '</span>').join('') + '</p></div></div>';
}
function itemHtml(it, i){
  const v = V[i], ch = v !== it.verdict;
  return '<div class="item"><div class="t"><div class="n">' + esc(it.name) + '<small>weight ' + it.weight + (it.critical ? ', critical' : '') + '</small></div><div class="seg" data-i="' + i + '">' + ['yes', 'partly', 'no', 'na'].map(k => '<button class="' + k + (v === k ? ' on' : '') + '" data-v="' + k + '">' + NAME[k] + '</button>').join('') + '</div></div>' +
    (it.reason ? '<div class="small muted" style="margin-top:5px">' + esc(it.reason) + '</div>' : '') +
    (it.quote ? '<button class="q" data-turn="' + it.turn + '"><b>' + (it.speaker === 'agent' ? 'Agent' : 'Customer') + ', line ' + it.turn + ':</b> &ldquo;' + mk(it.quote) + '&rdquo;</button>' : '') +
    (!it.verdict && !v ? '<div class="rv"><b>Your decision.</b> ' + esc(it.why) + '</div>' : '') + (ch ? '<div class="small" style="margin-top:6px;color:#5e5ce6;font-weight:650">Set by the reviewer</div>' : '') + '</div>';
}
function draw(){ $('#head').innerHTML = head(); $('#card1').innerHTML = R.items.map(itemHtml).join('');
  document.querySelectorAll('.seg button').forEach(b => b.onclick = () => { const i = +b.parentNode.dataset.i; V[i] = V[i] === b.dataset.v ? R.items[i].verdict : b.dataset.v; draw(); });
  document.querySelectorAll('.q').forEach(b => b.onclick = () => { document.querySelectorAll('.tn.hit').forEach(x => x.classList.remove('hit')); const t = $('#t' + b.dataset.turn); if (t) { t.classList.add('hit'); t.scrollIntoView({ behavior: 'smooth', block: 'center' }); } });
  $('#js').textContent = JSON.stringify(out(), null, 2); }
function out(){ const c = calc(), o = JSON.parse(JSON.stringify(R.json)); o.score = c.score; o.evidence_coverage = c.cover; o.score_range = [c.low, c.high]; o.items.forEach((x, i) => { x.set_by = V[i] === R.items[i].verdict ? (V[i] ? 'draft' : 'open') : 'reviewer'; x.verdict = V[i] || 'review'; }); o.human_review = c.left ? 'open items' : 'verdicts complete'; return o; }
const tasksText = () => R.tasks.map((t, i) => (i + 1) + '. ' + t.task + ' (' + t.owner + ', ' + (t.due || 'no time given') + ')').join('\n');
const coachText = () => 'What went well\n' + (R.strengths.map(s => '- ' + s.note).join('\n') || '- (nothing with proof)') + '\n\nTo practise\n' + (R.coaching.map(s => '- ' + s.note + (s.say ? '\n  Try: "' + s.say + '"' : '')).join('\n') || '- (nothing with proof)');
function render(r){
  R = r; V = r.items.map(i => i.verdict); let h = '';
  if (arr(r.fallbacks).length) h += '<div class="fb"><b>Rule-based fallback used.</b> ' + esc(r.fallbacks.join(' · ')) + '</div>';
  h += '<div class="card" id="head" style="margin-top:0"></div>';
  if (r.alerts.length) h += '<div class="card" id="alerts"><h3>Moments to check first <small>found by rules in code</small></h3>' + r.alerts.map(a => '<div class="al"><b>' + esc(a.title) + '.</b> Line ' + a.turn + ': &ldquo;' + mk(a.quote) + '&rdquo;</div>').join('') + '</div>';
  h += '<div class="card" id="score"><h3>Scorecard <small>change any verdict, the score follows</small></h3><div id="card1"></div></div>';
  h += '<div class="two" id="coach"><div class="card"><h3>Coaching notes <small>draft</small></h3><p style="margin:0 0 8px;font-size:14px;line-height:1.55">' + esc(r.summary) + '</p><div class="small muted" style="margin-top:10px"><b>What went well</b></div>' + (r.strengths.map(s => '<div class="co">' + esc(s.note) + '</div>').join('') || '<div class="co muted">Nothing with proof.</div>') + '<div class="small muted" style="margin-top:10px"><b>To practise</b></div>' + (r.coaching.map(s => '<div class="co"><b>' + esc(s.item) + '.</b> ' + esc(s.note) + (s.say ? '<span class="say">' + esc(s.say) + '</span>' : '') + '</div>').join('') || '<div class="co muted">Nothing with proof.</div>') + '</div>' +
    '<div class="card"><h3>Follow-up tasks</h3>' + (r.tasks.map(t => '<div class="co"><b>' + esc(t.task) + '</b><br><span class="chip neu">' + esc(t.owner) + '</span><span class="chip ' + (t.due ? 'mix' : 'neu') + '">' + esc(t.due || 'no time given') + '</span>' + (t.quote ? '<div class="small muted" style="margin-top:4px">Line ' + t.turn + ': &ldquo;' + mk(t.quote) + '&rdquo;</div>' : '') + '</div>').join('') || '<p class="small muted">No promise was made in this call.</p>') + '</div></div>';
  h += '<div class="btns" style="margin:0 0 14px"><button class="sm" id="cc">Copy coaching notes</button><button class="sm" id="ct">Copy tasks</button><button class="sm" id="cj">Copy result JSON</button></div>';
  h += '<div class="card" id="call"><h3>Transcript the AI saw <small>click a quote above to find its line</small></h3><div class="tr">' + r.transcript.map(t => '<div class="tn ' + (t.who === 'agent' ? 'a' : 'c') + '" id="t' + t.n + '"><small>' + t.n + ' · ' + (t.who === 'agent' ? 'Agent' : 'Customer') + '</small>' + mk(t.text) + '</div>').join('') + '</div></div>';
  h += '<div class="card" id="json"><h3>Result JSON <small>for a sheet, a CRM or a dashboard</small></h3><div class="json" id="js"></div></div>';
  const tr = []; if (r.checks.rejected_quotes) tr.push(r.checks.rejected_quotes + ' AI quote(s) rejected: the words are not in the call'); if (r.checks.guarded) tr.push(r.checks.guarded + ' AI note(s) removed by the guard');
  h += '<p class="small muted">' + tr.map(x => esc(x) + ' · ').join('') + 'Engine: ' + esc(arr(r.models).join(', ') || 'rules only') + ' · processed in ' + esc(r.seconds) + ' s.</p>';
  $('#out').innerHTML = h; draw();
  $('#cc').onclick = e => copyText(coachText(), e.target); $('#ct').onclick = e => copyText(tasksText(), e.target); $('#cj').onclick = e => copyText(JSON.stringify(out(), null, 2), e.target);
}
"""


def cards_json():
    return {k: {"name": n, "items": [dict(name=a, look=l, weight=w, critical=bool(c)) for w, c, a, l in its]} for k, (n, its) in CARDS.items()}


def page_html(api=API, repo=REPO):
    return page("AI Call Center Quality Scorer · live n8n demo · Saizul Amin",
                "Live n8n demo: score a call transcript in English, Bangla or Banglish against your own scorecard. Every verdict needs a quote from the call, code calculates the score and a person decides the rest.",
                EXTRA_CSS, BODY, JS.replace("__API__", api).replace("__SAMPLES__", _json.dumps(SAMPLES, ensure_ascii=False)).replace("__CARDS__", _json.dumps(cards_json(), ensure_ascii=False)), repo)
