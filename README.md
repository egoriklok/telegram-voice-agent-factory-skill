# OmniRoute Telegram Bot Factory Skill

This repository is for AI agents. It packages the deployment experience from the Telegram voice Business Navigator into a reusable skill, intake form, and verifier.

Primary source repositories:

- Full implementation with paid-function surface: `https://github.com/egoriklok/telegram-voice-cjm-bot`
- Free non-commercial demo without monetization: `https://github.com/egoriklok/telegram-voice-business-navigator-free-demo`

Use this repo when an AI agent must create a new Telegram voice interview bot for another content domain, connected to OmniRoute, with temporary memory, adaptive questions, Mini App, HTML, Excel, and optional monetization.

## Contents

- `skills/omniroute-telegram-bot-factory/SKILL.md` - the skill an AI agent should load.
- `skills/omniroute-telegram-bot-factory/references/` - deployment, customization, monetization, and source-map references.
- `skills/omniroute-telegram-bot-factory/scripts/render_agent_plan.py` - turns a filled JSON form into an implementation plan.
- `skills/omniroute-telegram-bot-factory/scripts/validate_agent_kit.py` - validates this agent kit.
- `forms/agent-intake-form.json` - machine-readable form to fill for a new bot.
- `forms/agent-intake-form.md` - human-readable version of the same form.
- `examples/filled-business-navigator-paid.json` - example filled form.

## Agent Quick Start

```bash
python3 skills/omniroute-telegram-bot-factory/scripts/validate_agent_kit.py .
python3 skills/omniroute-telegram-bot-factory/scripts/render_agent_plan.py forms/agent-intake-form.json --output IMPLEMENTATION_PLAN.md
```

Then use `$omniroute-telegram-bot-factory` with the filled form and the target GitHub/VPS credentials provided by the operator.

## Autonomy Boundary

The agent can clone, customize, test, deploy, configure systemd/nginx, and publish GitHub repos autonomously after credentials are supplied. It must not invent or commit Telegram tokens, OmniRoute API keys, SSH keys, domains, or payment decisions.
