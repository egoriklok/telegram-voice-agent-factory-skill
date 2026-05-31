---
name: omniroute-telegram-bot-factory
description: Build and deploy Telegram voice interview bots from a source repository that uses OmniRoute/LLM, Telegram Bot API, Mini App, HTML export, Excel export, temporary interview memory, and optional paid functions. Use when an AI agent must adapt the business-navigator bot pattern to a different content domain, create or update a repo, configure OmniRoute and Telegram, enable monetization when requested, and deploy autonomously to an Ubuntu VPS with systemd and HTTPS.
---

# OmniRoute Telegram Bot Factory

Use this skill to turn a filled agent intake form into a deployed Telegram voice bot. The reference implementation is the Business Navigator bot, but the workflow must generalize to any structured interview task: education, onboarding, diagnostics, audit, coaching, lead qualification, product discovery, or internal operations.

## Operating Contract

Do not invent secrets. If a token, VPS host, SSH user, domain, OmniRoute key, or payment decision is missing, continue with repo preparation and produce a blocking credentials checklist instead of pretending deployment succeeded.

Use the full source repo when paid functions are required:

- `https://github.com/egoriklok/telegram-voice-cjm-bot`

Use the free non-commercial demo repo only when monetization must be absent:

- `https://github.com/egoriklok/telegram-voice-business-navigator-free-demo`

## Workflow

1. Read the filled form first. If none is provided, ask the operator to fill `references/intake-form.md` or the JSON form at the repo root.
2. Read `references/source-repo-map.md` to understand the template modules and source repo choice.
3. Clone the selected source repo into a new target repo or branch.
4. Adapt the domain content:
   - interview questions and modes
   - LLM prompts and recommendation sections
   - workbook sheet names and columns
   - HTML report sections
   - Mini App labels and cards
   - Telegram welcome, commands, buttons, privacy copy
5. Configure OmniRoute and Telegram in `.env` without committing secrets.
6. Configure paid functions only if the form explicitly requests monetization. Follow `references/monetization.md`.
7. Deploy to VPS using `references/vps-deployment.md`.
8. Verify:
   - Python tests pass
   - Mini App builds
   - bot service is active
   - `/start`, voice answer, `/finish`, Mini App URL, HTML, and Excel exports work
   - paid buttons and commands exist only when monetization is requested
9. Commit, push, and report exact repo URL, commit SHA, VPS service state, public Mini App URL, and remaining manual credentials if any.

## Required Resources

- Read `references/intake-form.md` when a user asks for "form", "бриф", "анкета", or a new domain.
- Read `references/customization-map.md` before editing source code.
- Read `references/vps-deployment.md` before touching deployment, systemd, nginx, TLS, or VPS.
- Read `references/monetization.md` before enabling Telegram Stars, paid CTAs, donation flows, or B2B/Plus-style offers.
- Run `scripts/render_agent_plan.py` against a filled JSON form to generate a deterministic implementation plan.
- Run `scripts/validate_agent_kit.py` before publishing this skill repo or after changing the skill.

## Non-Negotiable Checks

- Never commit `.env`, tokens, Telegram payment provider data, SSH keys, or OmniRoute API keys.
- Never claim "deployed" unless the VPS service status and public HTTPS endpoint were checked.
- Never claim "paid functions enabled" unless BotFather commands, Telegram buttons, and payment/lead-capture flow were tested.
- Keep the generated bot domain-specific: do not leave Business Navigator wording in a new domain unless the form asks for it.
- Keep Mini App, HTML, and Excel as three different views of the same strategy/result, not three unrelated outputs.
