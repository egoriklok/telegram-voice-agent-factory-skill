# Intake Form Reference

The form is the contract between the operator and the AI agent. Use the JSON form when automation matters and the Markdown form when interviewing a human operator.

Required form files in this repo:

- `forms/agent-intake-form.json`
- `forms/agent-intake-form.md`
- `examples/filled-business-navigator-paid.json`

Minimum fields that must be known before live deployment:

- `project.source_repo_url`
- `project.target_repo_full_name`
- `project.domain`
- `project.primary_user`
- `project.core_promise`
- `omniroute.model`
- `telegram.bot_token_secret_name`
- `vps.host`
- `vps.ssh_user`
- `vps.app_dir`
- `vps.service_name`
- `vps.domain`
- `outputs.miniapp_public_url`
- `monetization.enabled`

If secrets are missing, create the repo, adapt code, generate `.env.example`, and stop before VPS/service mutation with a credentials checklist.

The agent should not ask a human to decide implementation details already implied by the form. Choose conservative defaults from the source repo and document deviations in the implementation plan.
