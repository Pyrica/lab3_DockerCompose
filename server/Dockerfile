FROM python:3.11-slim

WORKDIR /app

COPY server.py .
COPY message.txt .

RUN pip install --no-cache-dir flask

EXPOSE 5000

CMD ["python", "server.py"]
