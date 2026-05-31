# Source Repo Map

Use this map before adapting a bot from the reference repository.

## Source Repositories

Full implementation with paid-function surface:

- URL: `https://github.com/egoriklok/telegram-voice-cjm-bot`
- Commit captured during skill creation: `b3abdca46e1d97f932a7c912d761fee3b55f8262`
- Use when monetization is required.

Free non-commercial demo:

- URL: `https://github.com/egoriklok/telegram-voice-business-navigator-free-demo`
- Commit captured during skill creation: `d072ad70a8ecf1b9e00d57af6d9f1524f25a7274`
- Use only when payments, donations, and monetization must be absent.

## Important Paths In The Full Source Repo

- `.env.example` - runtime configuration and OmniRoute/Telegram/Mini App variables.
- `src/cjm_voice_bot/bot.py` - Telegram routes, buttons, commands, welcome text, paid CTA handlers, final delivery flow.
- `src/cjm_voice_bot/interview.py` - question bank, modes, ordering, and labels.
- `src/cjm_voice_bot/llm.py` - OmniRoute client, adaptive question prompt, final recommendation prompt.
- `src/cjm_voice_bot/workbook.py` - Excel workbook tabs and generated table content.
- `src/cjm_voice_bot/html_report.py` - static HTML strategy report.
- `src/cjm_voice_bot/miniapp_data.py` - JSON snapshot for Mini App.
- `miniapp/src/` - React/Vite/shadcn UI Mini App.
- `scripts/setup.sh` - Python environment and Vosk model setup.
- `scripts/run_bot.sh` - local runtime entrypoint.
- `scripts/install_user_service.sh` - systemd user service pattern.
- `docs/TELEGRAM_REGISTRATION.md` - BotFather command list and profile setup.

## Adaptation Rule

Keep the architecture and output pipeline. Replace the content layer:

- question wording
- labels and sheet names
- HTML/Mini App section titles
- LLM prompt criteria
- welcome/help/profile copy
- paid CTA text and amounts when monetization is enabled

Do not rewrite the Telegram polling, session store, voice transcription, workbook generation, Mini App server, or OmniRoute transport unless the form requires a different runtime.
