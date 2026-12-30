FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Création de l'utilisateur non-root
RUN adduser --disabled-password --gecos "" celeryuser

# Installation des dépendances Celery et du projet
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code et attribution des droits
COPY --chown=celeryuser:celeryuser . .

USER celeryuser

# Démarrage du worker Celery (adaptez 'app.celery_app' selon le chemin de votre instance Celery)
CMD ["celery", "-A", "app.celery_app", "worker", "--loglevel=info"]
