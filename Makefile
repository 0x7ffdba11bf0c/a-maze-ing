VENV     = .venv
PYTHON   = $(VENV)/bin/python
PIP      = $(VENV)/bin/pip
MAIN     = main.py
CONFIG   = config.txt

all: install

$(VENV)/bin/activate:
	python3 -m a-maze-ing $(VENV)

install: $(VENV)/bin/activate requirements.txt
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

run: install
	$(PYTHON) $(MAIN) $(CONFIG)

debug: install
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

lint: install
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache

fclean: clean
	rm -rf $(VENV)

re: fclean all

.PHONY: all install run debug lint clean fclean re
