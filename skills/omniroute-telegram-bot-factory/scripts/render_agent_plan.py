#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


REQUIRED_PATHS = (
    ("project", "bot_name"),
    ("project", "target_repo_full_name"),
    ("project", "source_repo_url"),
    ("project", "domain"),
    ("project", "primary_user"),
    ("project", "core_promise"),
    ("omniroute", "model"),
    ("telegram", "bot_token_secret_name"),
    ("outputs", "miniapp_public_url"),
    ("monetization", "enabled"),
    ("vps", "host"),
    ("vps", "ssh_user"),
    ("vps", "app_dir"),
    ("vps", "service_name"),
    ("vps", "domain"),
)


def load_form(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit("Form root must be a JSON object.")
    return data


def get_nested(data: dict[str, Any], path: tuple[str, str]) -> Any:
    current: Any = data
    for part in path:
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def missing_required(data: dict[str, Any]) -> list[str]:
    missing: list[str] = []
    for path in REQUIRED_PATHS:
        value = get_nested(data, path)
        if value is None or value == "" or value == []:
            missing.append(".".join(path))
    return missing


def render(data: dict[str, Any], source_name: str) -> str:
    project = data["project"]
    omniroute = data["omniroute"]
    telegram = data["telegram"]
    outputs = data["outputs"]
    monetization = data["monetization"]
    vps = data["vps"]
    sections = ", ".join(data.get("interview", {}).get("sections", []))
    required_outputs = ", ".join(data.get("interview", {}).get("required_outputs", []))
    paid = "enabled" if monetization.get("enabled") else "disabled"

    lines = [
        "# Implementation Plan",
        "",
        f"Generated from: `{source_name}`",
        "",
        "## Target",
        "",
        f"- Bot: {project['bot_name']}",
        f"- Domain: {project['domain']}",
        f"- User: {project['primary_user']}",
        f"- Promise: {project['core_promise']}",
        f"- Target repo: `{project['target_repo_full_name']}`",
        f"- Source repo: `{project['source_repo_url']}`",
        "",
        "## Content Adaptation",
        "",
        f"- Interview sections: {sections}",
        f"- Required outputs: {required_outputs}",
        "- Replace questions, labels, LLM prompts, workbook tabs, HTML sections, Mini App cards, and Telegram copy.",
        "- Search for old source-domain terms before final delivery.",
        "",
        "## Runtime",
        "",
        f"- OmniRoute model: `{omniroute['model']}`",
        f"- Telegram token source: `{telegram['bot_token_secret_name']}`",
        f"- Mini App URL: `{outputs['miniapp_public_url']}`",
        f"- Monetization: {paid}",
        "",
        "## VPS",
        "",
        f"- Host: `{vps['host']}`",
        f"- SSH user: `{vps['ssh_user']}`",
        f"- App dir: `{vps['app_dir']}`",
        f"- Service: `{vps['service_name']}`",
        f"- Domain: `{vps['domain']}`",
        "",
        "## Execution Checklist",
        "",
        "1. Clone source repo and create target repo.",
        "2. Adapt content modules and tests.",
        "3. Configure `.env.example`; keep real `.env` untracked.",
        "4. Run Python tests.",
        "5. Build Mini App.",
        "6. Deploy to VPS under systemd.",
        "7. Configure nginx and HTTPS.",
        "8. Verify Telegram `/start`, voice answer, `/finish`, Mini App, HTML, and Excel.",
        "9. Verify paid flow when monetization is enabled.",
        "10. Commit, push, and report repo URL, commit SHA, service state, and public URL.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Render an implementation plan from the agent intake JSON form.")
    parser.add_argument("form", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    data = load_form(args.form)
    missing = missing_required(data)
    if missing:
        raise SystemExit("Missing required fields: " + ", ".join(missing))
    plan = render(data, str(args.form))
    if args.output:
        args.output.write_text(plan, encoding="utf-8")
    else:
        print(plan, end="")


if __name__ == "__main__":
    main()
