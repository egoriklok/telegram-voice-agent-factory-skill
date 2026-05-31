#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED_FILES = (
    "README.md",
    "forms/agent-intake-form.json",
    "forms/agent-intake-form.md",
    "examples/filled-business-navigator-paid.json",
    "skills/omniroute-telegram-bot-factory/SKILL.md",
    "skills/omniroute-telegram-bot-factory/agents/openai.yaml",
    "skills/omniroute-telegram-bot-factory/references/intake-form.md",
    "skills/omniroute-telegram-bot-factory/references/source-repo-map.md",
    "skills/omniroute-telegram-bot-factory/references/customization-map.md",
    "skills/omniroute-telegram-bot-factory/references/monetization.md",
    "skills/omniroute-telegram-bot-factory/references/vps-deployment.md",
    "skills/omniroute-telegram-bot-factory/scripts/render_agent_plan.py",
)

REQUIRED_TERMS = (
    "https://github.com/egoriklok/telegram-voice-cjm-bot",
    "https://github.com/egoriklok/telegram-voice-business-navigator-free-demo",
    "OmniRoute",
    "Telegram",
    "Mini App",
    "HTML",
    "Excel",
    "VPS",
)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def main() -> None:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
    errors: list[str] = []

    for rel_path in REQUIRED_FILES:
        if not (root / rel_path).is_file():
            errors.append(f"missing required file: {rel_path}")

    skill_path = root / "skills/omniroute-telegram-bot-factory/SKILL.md"
    if skill_path.is_file():
        skill_text = read_text(skill_path)
        if "TODO" in skill_text:
            errors.append("SKILL.md still contains TODO")
        if "name: omniroute-telegram-bot-factory" not in skill_text:
            errors.append("SKILL.md frontmatter name is incorrect")
        if "description:" not in skill_text:
            errors.append("SKILL.md frontmatter description is missing")

    repo_text = "\n".join(
        read_text(path)
        for path in root.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and path.suffix in {".md", ".yaml", ".json", ".py"}
    )
    for term in REQUIRED_TERMS:
        if term not in repo_text:
            errors.append(f"required term missing from agent kit: {term}")

    for form_rel in ("forms/agent-intake-form.json", "examples/filled-business-navigator-paid.json"):
        form_path = root / form_rel
        if form_path.is_file():
            try:
                form = json.loads(read_text(form_path))
            except json.JSONDecodeError as exc:
                errors.append(f"{form_rel} is invalid JSON: {exc}")
                continue
            for top_key in ("project", "interview", "omniroute", "telegram", "outputs", "monetization", "vps", "verification"):
                if top_key not in form:
                    errors.append(f"{form_rel} missing top-level key: {top_key}")

    if errors:
        for error in errors:
            print(error)
        raise SystemExit(1)
    print("agent kit validation passed")


if __name__ == "__main__":
    main()
