FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

RUN useradd --system --no-create-home appuser

RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

ENTRYPOINT [ "fastapi" ]

CMD [ "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000" ]