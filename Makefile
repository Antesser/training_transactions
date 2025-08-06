start:
	uvicorn app.main:app --reload

lint:
	ruff check --fix