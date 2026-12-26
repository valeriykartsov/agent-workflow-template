#!/usr/bin/env python3
"""Детерминированная проверка целостности шаблонного репозитория.

Проверяет, что:
- CLAUDE.md — тонкий роутер, не содержит собственного контента;
- ключевые файлы, на которые ссылается AGENTS.md, существуют;
- specs содержат обязательные секции.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def check_claude_is_router() -> None:
    p = ROOT / "CLAUDE.md"
    if not p.exists():
        errors.append("CLAUDE.md отсутствует")
        return
    content = p.read_text().strip()
    if not content.startswith("@AGENTS.md"):
        errors.append(
            "CLAUDE.md должен быть роутером: начинаться с '@AGENTS.md' "
            "и не содержать собственного контента"
        )


def check_referenced_files() -> None:
    required = [
        "AGENTS.md",
        "GLOSSARY.md",
        "docs/workflow.md",
        "specs/README.md",
    ]
    for rel in required:
        if not (ROOT / rel).exists():
            errors.append(f"Отсутствует обязательный файл: {rel}")


def check_specs() -> None:
    specs = ROOT / "specs"
    if not specs.exists():
        return
    required_headers = ("## Сценарий", "## Требования", "## Критерии готовности")
    for spec in specs.glob("*.md"):
        if spec.name == "README.md":
            continue
        text = spec.read_text()
        for header in required_headers:
            if header not in text:
                errors.append(f"{spec.name}: нет секции '{header}'")


check_claude_is_router()
check_referenced_files()
check_specs()

if errors:
    print("Ошибки:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print("OK: репозиторий целостен")
