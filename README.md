# AI Call Center Quality Scorer

Connected n8n workflows check a call transcript against a quality scorecard you can edit. Code first masks phone, card, email and secret numbers, splits the call into turns and counts the talk share. A free AI model then gives a verdict for each scorecard item and has to copy a word-for-word quote as proof. Code looks for every quote in the transcript, rejects the ones that are not there and calculates the weighted score. Items without proof get no points and go to the reviewer. The result also has coaching notes, follow-up tasks and moments to check first, for calls in English, Bangla or Banglish. It is a draft for a human reviewer and does not decide about staff. All sample calls are fictional.

**Live web UI:** https://n8n.saizul.com/webhook/call-quality-scorer  
**n8n form version:** https://n8n.saizul.com/form/demo-call-quality-scorer  
**Case study:** https://saizul.com/project/?id=ai-call-quality-scorer

![Complaint call with a missed critical item: moments to check first, verdicts and the word-for-word quotes behind them (fictional call)](screenshots/ui-bad.webp)

> **Note:** This public demo runs on free AI models (Groq gpt-oss and OpenRouter free models), so accuracy is limited. With paid, better models the output is much better.
>
> **নোট:** এই ডেমোতে ফ্রি AI মডেল ব্যবহার করা হয়েছে, তাই নির্ভুলতা সীমিত। পেইড ও উন্নত মডেল ব্যবহার করলে আউটপুট অনেক ভালো হবে।

## The problem

Quality teams in call centers usually listen to a small sample of calls, because listening and filling in a scorecard takes longer than the call itself. Two reviewers can also give the same call different scores. A general AI chatbot can produce a score in seconds, but it does not show what the score is based on, it can quote a sentence nobody said, and it may receive card and phone numbers that were spoken during the call. A score about a person needs evidence that someone can check.

## Architecture

```mermaid
flowchart LR
  S0["Call transcript in<br/><small>English · Bangla · Banglish</small>"]
  S1["Input check + rate limit<br/><small>4 turns, 40 words, 5,000 characters</small>"]
  S2["SW1 · Mask and split<br/><small>code · numbers out, turns, talk share</small>"]
  S3["SW2 · Verdict with a quote<br/><small>AI · one verdict per scorecard item</small>"]
  S4["Check every quote<br/><small>code · not in the call = rejected</small>"]
  S5["Weighted score<br/><small>code · range, open items, critical items</small>"]
  S6["SW3 · Coaching and tasks<br/><small>AI · friendly notes for next time</small>"]
  S7["Text guard<br/><small>code · no discipline, no invented numbers</small>"]
  S8["Draft for the reviewer<br/><small>change a verdict, the score follows</small>"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
  S5 --> S6
  S6 --> S7
  S7 --> S8
  classDef ai fill:#eef0ff,stroke:#5e5ce6
  class S3 ai
  class S6 ai
```

| Entry point | URL | Returns |
|---|---|---|
| Custom web UI | `GET /webhook/call-quality-scorer` | HTML page (`ui/index.html`), served by a Respond to Webhook node |
| JSON API | `POST /webhook/call-quality-scorer-api` | JSON used by the web UI (CORS enabled, errors returned as `{ok:false,error}`) |
| n8n form | `/form/demo-call-quality-scorer` | Server-rendered result page (separate small workflow that calls the main one) |

### Example API call

```bash
curl -s -X POST https://n8n.saizul.com/webhook/call-quality-scorer-api -H 'Content-Type: application/json' \
  -d '{"card":"support","lang":"English","transcript":"Agent: Good morning, this is Nadia from Meghna Mart. How can I help you?\nCustomer: ..."}'
```

## Workflows (5)

| File | Workflow | What it does |
|---|---|---|
| `workflows/sub1-prepare.json` | CS-CQ · Call quality · 1 Mask, split turns, talk share (code only) | Code only. It replaces email addresses, card numbers, phone numbers, codes after words such as OTP or PIN, other long numbers and numbers spoken as words, in Latin and Bangla digits. The original text is dropped before any AI call. Then it splits the call into turns, counts the talk share, the agent questions and the longest agent turn, and flags moments to check first, for example an agent who asks for a secret code. |
| `workflows/sub2-score.json` | CS-CQ · Call quality · 2 Verdict with a quote (AI) + check and score (code) | The free LLM answers yes, partly, no or not applicable for every scorecard item and copies a quote from the call. Code searches each quote in the transcript and checks that a positive verdict points to a line of the agent. No valid quote means no points and a mark for the reviewer. The score is calculated in code from the weights of the proven items, with the lowest and highest possible result. Below 50% proven weight there is no score. |
| `workflows/sub3-coach.json` | CS-CQ · Call quality · 3 Coaching + follow-up tasks (AI, checked by code) | The free LLM writes a short summary, what went well, up to a few notes for next time and follow-up tasks with a quote. A guard in code removes text about discipline, pay or personality and numbers that are not in the call. Tasks for a supervisor, such as a legal complaint to answer, come from rules in code. |
| `workflows/main.json` | CASE · AI Call Center Quality Scorer (public demo · main) | Serves the custom web UI (GET) and its JSON API (POST), and is also called by the form entry workflow. It checks the length of the text, the speaker labels and the scorecard, applies an hourly and daily rate limit, runs the three sub-workflows and reports any failed step as a friendly error. |
| `workflows/form-entry.json` | CS-CQ · Call quality · Form entry (public n8n form) | A small public n8n form workflow that sends the transcript to the main workflow and shows the result page. It is separate because n8n does not allow a Form Trigger and Respond to Webhook nodes in one workflow. |

## What code decides (not the AI)

| Step | Rule in code |
|---|---|
| Masking | Email addresses, card numbers, phone numbers, codes after words such as OTP or PIN, other long numbers and numbers spoken as words are replaced before any AI call, in Latin and Bangla digits. The original text is dropped |
| Turns | The call is split by `Agent:` / `Customer:` (Bangla labels work too); word counts, talk share, agent questions and the longest agent turn are counted |
| Quote check | Every quote from the AI has to exist in the transcript. A quote that is not there rejects the verdict |
| Speaker check | A yes or a partly needs a line of the agent, not of the customer |
| No proof | An item without a valid quote gets no points and is marked for the reviewer. This includes a no without a quote and an item the AI calls not applicable |
| Score | yes = full weight, partly = half, no = 0, divided by the weight of the items with proof |
| No score | If less than half of the weight has proof, there is no score |
| Range | The lowest and highest score that are possible once the open items are decided. The good labels use the lowest value |
| Critical items | A no on a critical item changes the status, whatever the score is |
| Moments to check | Rules flag an agent who asks for a secret code, rude words, a request for a manager and a legal complaint |
| Text guard | Notes with words about discipline, pay or personality, or with numbers that are not in the call, are removed |

The scorecards are editable, and every verdict can be changed on the page; the score follows at once.

**This is a tool for a human reviewer.** It does not decide about staff, it does not detect emotions, and its draft score must not be used alone for pay, warnings or dismissal. All companies, people and calls are **fictional**.

### Workflow diagrams (rendered from the workflow JSON)

**Main workflow, diagram rendered from the workflow JSON: web UI and JSON API entry points, input check, rate limit and three sub-workflow calls**

![Main workflow, diagram rendered from the workflow JSON: web UI and JSON API entry points, input check, rate limit and three sub-workflow calls](screenshots/wf-main.webp)

**Sub-workflow 1, diagram rendered from the workflow JSON: code masks private numbers, splits the turns and counts the talk share**

![Sub-workflow 1, diagram rendered from the workflow JSON: code masks private numbers, splits the turns and counts the talk share](screenshots/wf-sub1-prepare.webp)

**Sub-workflow 2, diagram rendered from the workflow JSON: AI gives a verdict with a quote, code checks the quote and calculates the score**

![Sub-workflow 2, diagram rendered from the workflow JSON: AI gives a verdict with a quote, code checks the quote and calculates the score](screenshots/wf-sub2-score.webp)

**Sub-workflow 3, diagram rendered from the workflow JSON: AI drafts coaching notes and tasks, code guards the wording**

![Sub-workflow 3, diagram rendered from the workflow JSON: AI drafts coaching notes and tasks, code guards the wording](screenshots/wf-sub3-coach.webp)

**Form entry workflow, diagram rendered from the workflow JSON: public n8n form that calls the main pipeline**

![Form entry workflow, diagram rendered from the workflow JSON: public n8n form that calls the main pipeline](screenshots/wf-form.webp)

### More screenshots

**Good support call: draft score with a quote for each scorecard item**

![Good support call: draft score with a quote for each scorecard item](screenshots/ui-good.webp)

**Banglish call with two open items: the score shows the possible range until the reviewer decides**

![Banglish call with two open items: the score shows the possible range until the reviewer decides](screenshots/ui-banglish.webp)

**Bangla support call scored with Bangla quotes**

![Bangla support call scored with Bangla quotes](screenshots/ui-bangla.webp)

**Coaching notes for next time and follow-up tasks with the line they come from**

![Coaching notes for next time and follow-up tasks with the line they come from](screenshots/ui-coaching.webp)

**The transcript the AI saw: the card number is masked before any AI call**

![The transcript the AI saw: the card number is masked before any AI call](screenshots/ui-transcript.webp)

**Result JSON for a sheet, a CRM or a dashboard, marked as a draft for human review**

![Result JSON for a sheet, a CRM or a dashboard, marked as a draft for human review](screenshots/ui-json.webp)

**Custom web UI served by the n8n workflow itself, with sample calls and an editable scorecard**

![Custom web UI served by the n8n workflow itself, with sample calls and an editable scorecard](screenshots/ui-input.webp)

## Try the demo

1. Open the call scorer and pick a sample: a good support call, a bad complaint call, a Bangla support call, a mixed Banglish call or a sales call. You can also paste your own anonymised text with Agent: and Customer: at the start of each line.
2. Choose a scorecard and edit the items, weights and critical marks if you like. Then press Score the call. In my tests a run took between 2 and 40 seconds, depending on how busy the free models were.
3. Read the verdicts and click a quote to jump to its line in the call.
4. Change a verdict you do not agree with and decide the open items. The score is calculated again at once.
5. Copy the coaching notes, the tasks or the result JSON.

## What it changes

- Every point in the score has a quote from the call behind it
- Items without proof stay open for the reviewer instead of getting a guess
- Phone, card and code numbers in the usual formats are masked before the AI reads the call
- The same weights and the same arithmetic for every call, calculated in code
- In production: transcripts from the phone system or a speech-to-text step, results in a sheet or CRM, and a reviewer who confirms each draft

## Run it on your own n8n

1. Create two credentials in n8n: **Groq** (free key from console.groq.com) and **OpenRouter** (free key from openrouter.ai). Only free models are used: Groq `openai/gpt-oss-120b` and `openai/gpt-oss-20b`, with OpenRouter `:free` NVIDIA Nemotron as the automatic fallback.
2. Import the JSON files from `workflows/` in this order:
   - `workflows/sub1-prepare.json` — CS-CQ · Call quality · 1 Mask, split turns, talk share (code only)
   - `workflows/sub2-score.json` — CS-CQ · Call quality · 2 Verdict with a quote (AI) + check and score (code)
   - `workflows/sub3-coach.json` — CS-CQ · Call quality · 3 Coaching + follow-up tasks (AI, checked by code)
   - `workflows/main.json` — CASE · AI Call Center Quality Scorer (public demo · main)
   - `workflows/form-entry.json` — CS-CQ · Call quality · Form entry (public n8n form)
3. Open every HTTP Request node and select your Groq or OpenRouter credential (the files contain placeholders, never keys).
4. In the main workflow point each *Execute Workflow* node to the imported sub-workflow, and in the form entry point it to the main workflow (n8n gives imported workflows new ids).
5. In the *Serve the web UI* node change the `API` constant inside the HTML to your own `/webhook/call-quality-scorer-api` address (or regenerate from `generator/`).
6. Publish the sub-workflows, then the main workflow and the form entry, and open `https://YOUR-N8N/webhook/call-quality-scorer`.

To change the ready-made scorecards edit `CARDS` in `generator/ui_m.py` and rebuild with `SZ_OUT=out python3 projects_m.py`. Weights can be any numbers from 1 to 100; the score is always a share of the total.

### Before you use real calls

- Tell customers and staff that calls are recorded and reviewed, and check which rules apply in your country.
- In the EU, AI systems that monitor and evaluate the performance and behaviour of workers are listed as high-risk in [Annex III of the AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3). Get legal advice before you use a tool like this there.
- Card validation codes must not stay in call recordings after authorization ([PCI SSC FAQ 1210](https://www.pcisecuritystandards.org/faqs/1210/)). Masking a transcript does not clean the audio file.
- Names are not masked. Remove them, or use a model provider that your data protection rules allow.
- Let two people score the same calls by hand first and compare, then compare them with the tool.

Every public entry point has an hourly and daily rate limit and validates its input. Data of successful runs is not stored by the workflows.

## FAQ

**Does the AI decide how good an agent is?**  
No. It prepares a draft for a person. The reviewer sees every quote, can change every verdict and decides the open items. The draft score should not be used alone for pay, warnings or dismissal.

**What happens when the AI invents a quote?**  
Code searches every quote in the transcript. A quote that is not there is rejected, the item gets no points and it is marked for the reviewer.

**Are phone and card numbers sent to the AI?**  
Code masks email addresses, phone, card and other long numbers, codes after words such as OTP or PIN and numbers spoken as words first. Unusual formats can slip through and names are not masked, so use anonymised text in the demo.

**Can I use my own scorecard?**  
Yes. There are ready-made cards for support, sales and complaint calls. You can rename items, change the description and the weight, mark an item as critical and add or remove items, from 3 to 12.

**Does it work with audio recordings?**  
The demo starts from text. A real setup adds a speech-to-text step before it, and that step must also mark who is speaking.

**What happens when the free AI models are busy?**  
The workflow retries, then tries a second Groq model and a free model on OpenRouter. If all are busy, simple word rules only point to lines that may matter. There is then no draft score, every verdict is left to the reviewer, and the result says so.

## Built by

Saizul Amin — AI agent and automation developer, Dhaka, Bangladesh. Want this connected to your real systems? https://saizul.com/ai-automation-services/ · https://saizul.com/contact/

More live demos: https://saizul.com/ai-automation-projects/

License: MIT
