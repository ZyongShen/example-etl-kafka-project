FROM python:3.11-slim

WORKDIR /app

COPY consumer.py .

RUN pip install kafka-python

CMD ["python3", "consumer.py"]
