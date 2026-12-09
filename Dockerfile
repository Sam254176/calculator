FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY mixed.csv .
COPY normal.csv .
COPY results.txt .
CMD ["python", "batch_runner.py", "normal.csv", "results.txt"]
