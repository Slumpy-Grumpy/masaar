# MASAAR — Check before you act

**A UAE-first AI digital-safety assistant (English / العربية).**
Paste a suspicious job offer, rental ad, bank SMS, WhatsApp message or delivery notice (or upload a
screenshot) and MASAAR gives a cautious risk assessment: the warning signs with evidence from the
message, safer next steps, what to do if you already paid or shared details, and verified official
UAE reporting channels.

**Live demo (rules-only, no AI):** https://claude.ai/artifact/1Q6KDEgohPzMq934xM44ap

![MASAAR screenshot](docs/preview.png)

## Highlights
- **AI analysis with guardrails**: OpenAI structured outputs (strict JSON schema), vision for screenshots,
  and a rule-based **safety floor** so the AI can't rate a message lower than CAUTION when strong scam signals are present.
- **Bilingual by design**: English and Arabic rules, results and full right-to-left layout.
- **Security-first backend**: magic-byte image validation, size-limited uploads, rate limiting, strict
  Content-Security-Policy, no logging of message content, contact details stripped from AI output.
- **Measured accuracy**: 60-message labelled EN/AR evaluation set to track false positives and false negatives.
- **Tested**: 26 automated tests (pytest), including the AI path with a simulated OpenAI client.

**Tech stack:** Python · FastAPI · OpenAI API · vanilla HTML/CSS/JS · pytest

Built by **Mohannad Elkhaldy**: Computer Engineering (University of Sharjah) · CompTIA Security+ · AWS Certified AI Practitioner.

## What's new in v1.2
- **Real AI analysis path**: OpenAI structured outputs (strict JSON schema), with
  category, evidence quotes per warning sign, next steps and "if you already shared" advice.
- **Screenshot understanding**: images go to the vision model, which reads Arabic/English text in them.
- **Arabic everywhere**: Arabic rules in demo mode (the old version rated Arabic scams "uncertain"),
  Arabic indicators, Arabic errors and notices, proper right-to-left layout.
- **Safety floor**: if MASAAR's own rules find strong warning signs (OTP/PIN requests,
  upfront fees, deposits before viewing), the AI cannot rate the message lower than CAUTION.
- **Verified knowledge base** (`backend/knowledge.py`): official UAE channels with sources and a
  review date. The AI is told not to give phone numbers or links, and any it gives are removed.
- **Security**: real image-type checking (not trusting the browser), size-limited upload reading,
  rate limiting, strict Content-Security-Policy and security headers, `no-store` on API responses,
  API docs hidden in production, no logging of message content, OpenAI timeouts.
- **New results screen**: risk badge and meter, category, evidence, steps, official channels,
  copy result, check another. Works on mobile.
- **26 automated tests**, including the AI path with a simulated OpenAI response.

## Easiest way (Windows)
Double-click **START-MASAAR.bat**. It sets everything up, asks for your key once in Notepad,
starts the server and opens the app in your browser.

## Run it locally by hand (Windows)
1. Install Python 3.11+ from https://www.python.org/downloads/ (tick "Add Python to PATH").
2. Open the `masaar` folder in VS Code → Terminal → New Terminal.
3. Run:
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements-dev.txt
   copy .env.example .env
   ```
4. Open `.env` and paste your key after `OPENAI_API_KEY=` (no quotes, no spaces). Save.
   Leave it empty to use the limited demo mode.
5. Start the app:
   ```powershell
   uvicorn backend.main:app --reload
   ```
6. Open http://127.0.0.1:8000 . The pill at the top says **AI analysis on** or **Demo mode**.
7. Run the tests any time: `python -m pytest -q`

Mac/Linux: use `python3 -m venv .venv`, `source .venv/bin/activate` and `cp .env.example .env`.

If PowerShell blocks `Activate.ps1`, run once:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Measuring accuracy (false positives / false negatives)
`tests/eval_messages.json` holds 60 labelled English and Arabic messages (37 scams, 23 genuine).
```powershell
python -m tests.evaluate          # rules only, free
python -m tests.evaluate --ai     # also the AI (uses your OpenAI credit, about 60 checks)
```
It prints how many scams were caught (missed ones = false negatives) and how many genuine
messages were flagged (false alarms = false positives). Rules were tuned on this set, so add
new real messages over time to keep the number honest.

## User feedback
Every result has a "Was this result right? 👍 / 👎" box. In the local app, votes are saved to
`data/feedback.jsonl` with only labels (vote, risk level, category, engine, language, what the
user says it really was). The message text is never stored. `data/` is git-ignored.

## Endpoints
- `GET /` app · `GET /api/health` status · `POST /api/analyze` (form fields: `message`, `language` = en|ar, optional `screenshot`) · `POST /api/feedback`
- `GET /docs` API docs (development only)

## Project structure
```text
masaar/
  backend/
    main.py        API routes, validation, OpenAI call
    analysis.py    rules (EN/AR), AI prompt + JSON schema, output cleaning, safety floor
    knowledge.py   verified UAE official channels (with sources + review date)
    security.py    rate limiter, image type check, security headers
  static/          app.js, app.css, favicon.svg
  tests/           test_demo.py, test_api.py, eval_messages.json, evaluate.py
  docs/            screenshot
  index.html
```

## Important limits (keep these honest in the product)
- An assessment is an indicator, not proof. "Few warning signs" never means verified safe.
- MASAAR does not verify senders, phone numbers, businesses or links, and does not open links.
- With a key configured, the text/screenshot is sent to OpenAI. Check OpenAI's data terms and
  tell users clearly before launch.
- Users must not submit passwords, OTPs, PINs, full card or Emirates ID numbers.

## Before a public launch (checklist)
- [ ] Re-check every entry in `backend/knowledge.py` on the official sites; update `LAST_REVIEWED`.
- [ ] Privacy policy + terms (Arabic and English); review UAE PDPL obligations with a lawyer.
- [ ] Rate limiting backed by a shared store (Redis) and the real client IP from your proxy.
- [ ] HTTPS only, `MASAAR_ENV=production`, `ALLOWED_ORIGINS` set to your domain.
- [ ] Spending limits/alerts on the OpenAI account; monitoring and error alerts (no message content in logs).
- [ ] Abuse protection (e.g. CAPTCHA after repeated use) and a feedback/report-a-mistake button.
- [ ] Evaluate accuracy on a test set of real (anonymised) UAE scam and genuine messages, both languages.
- [ ] Independent security review before going live.
