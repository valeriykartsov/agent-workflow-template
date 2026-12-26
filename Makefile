.PHONY: install test check

install:
	@echo "Установка зависимостей проекта пока не настроена"
# например: pip install -r requirements.txt

test:
	@echo "Тесты проекта пока не настроены"
# например: pytest -q

check: test
	python3 tools/check_repo.py
