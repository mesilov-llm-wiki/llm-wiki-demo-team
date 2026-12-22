.PHONY: help init up keys check ask web gaps logs down reset
KEY ?= reader

help:            ## список команд
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/'
init:            ## создать .env и сгенерировать внутренние секреты
	@bin/demo init
up: init         ## поднять стенд и выпустить виртуальные ключи
	@git submodule update --init
	docker compose up -d --wait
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
logs:            ## логи прокси и MCP-сервера
	docker compose logs -f litellm mcp
down:            ## остановить стенд, данные сохранить
	docker compose down
reset:           ## остановить стенд и удалить его данные и ключи
	docker compose down -v
	rm -f .keys.json
