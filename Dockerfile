FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY mixed.csv .
COPY normal.csv .
COPY results.txt .
COPY results_mixed.txt .
COPY intended_result.csv .
COPY intended_results_mixed.csv .
COPY smoke_test.py .
CMD ["python", "batch_runner.py", "normal.csv", "results.txt"]
CMD ["python", "batch_runner.py", "mixed.csv", "results_mixed.txt"]
CMD ["python", "smoke_test.py",]
