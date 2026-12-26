.PHONY: install test check

install:
	@echo "Установка зависимостей проекта не настроена. Для проверки структуры нужны Make и Python 3.11."
# например: pip install -r requirements.txt

test:
	@echo "Тесты и линт проекта не настроены. Добавьте их в Makefile при запуске проекта."
# например: pytest -q

check: test
	python3 tools/check_repo.py
