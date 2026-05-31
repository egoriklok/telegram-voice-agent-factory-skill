# Customization Map

Use this checklist when adapting the source bot to a new domain.

## Domain Content

1. Replace `src/cjm_voice_bot/interview.py`.
   - Keep the `Question` structure.
   - Preserve quick/full/expert modes.
   - Ensure each required output has enough source questions.
2. Replace LLM prompts in `src/cjm_voice_bot/llm.py`.
   - Adaptive question prompt must use previous answers as temporary project memory.
   - Final recommendation prompt must generate domain-specific recommendations, risks, and next actions.
3. Replace output mapping in:
   - `src/cjm_voice_bot/workbook.py`
   - `src/cjm_voice_bot/html_report.py`
   - `src/cjm_voice_bot/miniapp_data.py`
   - `miniapp/src/demo.ts`
4. Replace Telegram copy in `src/cjm_voice_bot/bot.py`.
   - `WELCOME`
   - share text
   - result views text
   - commands and button labels
   - privacy and data copy

## Output Contract

Mini App, HTML, and Excel must be three views of one result:

- Mini App: mobile-first interactive summary.
- HTML: readable report for browser, print, or partner sharing.
- Excel: editable structured workbook with evidence, metrics, and implementation tables.

## Test Contract

Update or add tests for:

- `/start` welcome and first question.
- buttons and command surface.
- temporary memory and adaptive question behavior.
- final generation creates xlsx, html, and miniapp json.
- paid functions present only when requested.
- no source-domain wording remains in the new domain.

## Search Before Final

Search the adapted repo for old domain terms. For the Business Navigator source, search at least:

- `Business Navigator`
- `Бизнес-Навигатор`
- `CJM`
- `business`
- `client path`
- `Plus`
- `B2B`

Keep any old terms only when the new domain intentionally uses them.
