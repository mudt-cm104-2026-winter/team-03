FROM python:3.12-slim

WORKDIR /app

COPY mini-siem/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY mini-siem/ .
COPY db.py .

EXPOSE 8000

CMD ["flask", "--app", "app", "run", "--host", "0.0.0.0", "--port", "8000"]
