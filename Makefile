.PHONY: install test check

install:
	@echo "TODO: опишите установку зависимостей"
	# например: pip install -r requirements.txt

test:
	@echo "TODO: опишите запуск тестов"
	# например: pytest -q

check: test
	python3 tools/check_repo.py
