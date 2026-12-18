.PHONY: install dev test lint run docker-build docker-run

install:
	python -m pip install -r requirements.txt

dev:
	python -m pip install -r requirements-dev.txt

lint:
	ruff check .

test:
	pytest --cov=grade_manager --cov-report=term-missing

run:
	python -m streamlit run Streamlit/grade-app.py

docker-build:
	docker build -t student-grade-manager .

docker-run:
	docker run --rm -p 8501:8501 student-grade-manager
