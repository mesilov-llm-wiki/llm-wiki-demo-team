.PHONY: help init up keys check ask web gaps logs down reset
KEY ?= reader
WIKIS := $(wildcard wikis/*/compose.yml)

help:            ## список команд
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/'
init:            ## создать .env и сгенерировать внутренние секреты
	@bin/demo init
up: init         ## поднять стенд и выпустить виртуальные ключи
	@git submodule update --init
	@# Изменений в Caddyfile Compose не замечает, поэтому прокси пересоздаём.
	docker compose up -d --force-recreate --wait proxy files
	@for f in $(WIKIS); do docker compose -f $$f up -d --wait || exit 1; done
	docker compose up -d --wait --remove-orphans
	@bin/demo keys
keys:            ## перевыпустить виртуальные ключи
	@bin/demo keys --force
check:           ## проверить права ключей и доступ к вики
	@bin/demo check
ask:             ## задать вопрос: make ask Q="..." [KEY=outsider]
	@bin/demo ask --key $(KEY) "$(Q)"
web:             ## открыть веб-интерфейс DSH [KEY=outsider]
	@bin/demo web --key $(KEY)
gaps:            ## показать журнал пробелов вики
	@bin/demo gaps
logs:            ## логи LiteLLM, прокси и MCP-серверов
	@$(foreach f,$(WIKIS),docker compose -f $(f) logs -f mcp & )docker compose logs -f litellm proxy
down:            ## остановить стенд, данные сохранить
	@for f in $(WIKIS); do docker compose -f $$f down || exit 1; done
	docker compose down
reset:           ## остановить стенд и удалить его данные и ключи
	@for f in $(WIKIS); do docker compose -f $$f down -v || exit 1; done
	docker compose down -v
	rm -f .keys.json
