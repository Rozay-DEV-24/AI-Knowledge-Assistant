PY ?= python
    VENV ?= .venv

    .PHONY: setup run test

    setup:
	$(PY) -m venv $(VENV)
	$(VENV)/Scripts/pip.exe install -U pip
	$(VENV)/Scripts/pip.exe install -r backend/requirements.txt

    run:
	$(VENV)/Scripts/uvicorn.exe app.main:app --reload --host 0.0.0.0 --port 8000

    test:
	$(VENV)/Scripts/python.exe -m pytest -q
