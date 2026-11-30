PYTHON ?= python
PYTEST ?= pytest

.PHONY: install run dry-run demo-trap test trap ui clean

install:
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(PYTHON) -m src.agent

ui:
	$(PYTHON) run_ui.py

dry-run:
	$(PYTHON) -m src.agent --dry-run

demo-trap:
	$(PYTHON) -m src.agent --demo-trap

test:
	$(PYTEST) -v tests/test_tools.py tests/test_safety.py tests/trap_tests.py

trap:
	$(PYTEST) -v tests/trap_tests.py

clean:
	rm -f STOP scholarpilot.db scholarpilot.db-journal
	rm -f library/*.pdf notes/*.md logs/*.jsonl logs/*.md

