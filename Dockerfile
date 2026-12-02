
FROM python:3.12-alpine

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .
COPY templates/ ./templates/

EXPOSE 5022

CMD ["gunicorn", "--bind", "0.0.0.0:5022", "import_hbkNath:app"]