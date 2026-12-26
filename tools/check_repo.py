#!/usr/bin/env python3
"""Детерминированная проверка целостности шаблонного репозитория.

Проверяет, что:
- CLAUDE.md — тонкий роутер, не содержит собственного контента;
- все обязательные файлы шаблона существуют;
- обязательные секции спецификаций заполнены.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = (
    ".gitignore",
    ".mcp.json",
    "AGENTS.md",
    "CLAUDE.md",
    "GLOSSARY.md",
    "Makefile",
    "README.md",
    ".github/pull_request_template.md",
    ".github/workflows/check.yml",
    "docs/workflow.md",
    "docs/adr/0001-adopt-template.md",
    "specs/README.md",
    "tools/check_repo.py",
)
REQUIRED_HEADERS = ("## Сценарий", "## Требования", "## Критерии готовности")
errors: list[str] = []


def check_required_files() -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Отсутствует обязательный файл: {rel}")

    router = ROOT / "CLAUDE.md"
    if router.is_file() and router.read_bytes() not in (b"@AGENTS.md", b"@AGENTS.md\n"):
        errors.append("CLAUDE.md должен содержать ровно одну строку @AGENTS.md")


def check_spec(spec: Path) -> None:
    text = re.sub(r"<!--.*?-->", "", spec.read_text(encoding="utf-8"), flags=re.DOTALL)
    sections: dict[str, bool] = {}
    current = ""
    fence = ""
    for line in text.splitlines():
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = ""
                continue
        else:
            opening = re.match(r"`{3,}|~{3,}", stripped)
            if opening:
                fence = opening.group()
                continue
            heading = re.match(r"(#{1,6})(?:\s+|$)", stripped)
            if heading:
                if len(heading.group(1)) <= 2:
                    current = re.sub(r"\s+#+$", "", stripped)
                    sections.setdefault(current, False)
                continue

        if current and stripped:
            sections[current] = True

    for header in REQUIRED_HEADERS:
        if header not in sections:
            errors.append(f"{spec.name}: нет секции '{header}'")
        elif not sections[header]:
            errors.append(f"{spec.name}: пустая секция '{header}'")


def check_specs() -> None:
    for spec in sorted((ROOT / "specs").glob("*.md")):
        if spec.name != "README.md" and spec.is_file():
            check_spec(spec)


check_required_files()
check_specs()

if errors:
    print("Ошибки:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print("OK: репозиторий целостен")
