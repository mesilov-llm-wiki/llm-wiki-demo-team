# Журнал изменений

Здесь записаны заметные изменения стенда. Формат —
[Keep a Changelog 1.1.0](https://keepachangelog.com/ru/1.1.0/), версии —
[SemVer](https://semver.org/lang/ru/). Версия стенда не совпадает с версией
MCP-сервера.

## [Unreleased]

## [0.1.0] - 2026-12-22

Первый выпуск: команда спрашивает агента, агент отвечает по вики со ссылками
на страницы, доступ к модели и вики выдаёт один виртуальный ключ.

### Added

- Стенд Docker Compose: LiteLLM Proxy с моделями z.ai, MCP-сервер вики
  и git-sync из комплекта `deploy/` сервера, PostgreSQL.
- Виртуальные ключи `reader` (модели и вики) и `outsider` (только модели).
  Ключ без явных прав не видит вики. Порт MCP-сервера на хосте закрыт.
- Подключение DeepSeek Harness отдельным слоем настроек, без изменения личного
  профиля: `make ask` для терминала, `make web` для веб-интерфейса. Агенту
  доступны только инструменты вики.
- Журнал пробелов: агент может записать через `report_gap`, чего не нашёл
  в вики. Показать журнал — `make gaps`.
- Передача `question_id` через LiteLLM в журналы MCP-сервера.
- `make check`: права ключей, поиск по вики, `question_id` и ответ модели.
- Описание стенда, схемы C4 и причины решений в `docs/design.md`.

### Проверенные версии

| Компонент | Версия |
|---|---|
| llm-wiki-mcp | 0.2.0 |
| LiteLLM Proxy | v1.114.2 |
| git-sync | v4.8.1 |
| PostgreSQL | 17.6 |
| DeepSeek Harness | 0.3.0-rc.4 |
| Модель | `glm-5.3-flash` |

### Известные ограничения

- Модель обычно описывает пробел в ответе, но `report_gap` не вызывает:
  [mesilov-llm-wiki-mcp#29](https://github.com/mesilov-llm-wiki/mesilov-llm-wiki-mcp/issues/29).
- DeepSeek Harness не передаёт `question_id`, поэтому его вызовы по вопросам
  не сгруппировать.
- LiteLLM хранит в своей базе тексты поисковых запросов к вики. Срок хранения
  не ограничен, `make reset` удаляет базу.
- Модель `glm-5.3` настроена, но не проверялась.

[Unreleased]: https://github.com/mesilov-llm-wiki/llm-wiki-demo-team/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/mesilov-llm-wiki/llm-wiki-demo-team/releases/tag/v0.1.0
