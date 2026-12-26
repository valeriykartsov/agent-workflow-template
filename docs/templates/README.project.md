# {{PROJECT_NAME}}

{{ONE_LINE_PURPOSE}}

## Архитектура

{{ARCHITECTURE_OVERVIEW}}

```mermaid
flowchart LR
    A["{{INPUT}}"] --> B["{{CORE_COMPONENT}}"] --> C["{{OUTPUT}}"]
```

## Быстрый старт

{{PREREQUISITES}}

```bash
make install
make check
```

{{RUN_INSTRUCTIONS}}

{{EXPECTED_RESULT}}

## Структура

| Путь | Назначение |
|---|---|
| `{{SOURCE_PATH}}` | {{SOURCE_DESCRIPTION}} |
| `{{TEST_PATH}}` | {{TEST_DESCRIPTION}} |
| [`specs/`](specs/) | Требования и критерии готовности |
| [`docs/adr/`](docs/adr/) | Архитектурные решения |

## Принятые решения

- [Принятие стандарта разработки](docs/adr/0001-adopt-template.md)
- [{{DECISION_TITLE}}]({{ADR_PATH}}) — {{DECISION_REASON}}

## Разработка

[Инструкции для агентов](AGENTS.md) · [Спецификации](specs/) · [Процесс работы](docs/workflow.md)

[{{SPEC_TITLE}}]({{SPEC_PATH}}) · [Результат проверки]({{PR_URL}})
