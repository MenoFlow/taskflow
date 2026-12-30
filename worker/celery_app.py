import os
from celery import Celery

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

celery_app = Celery(
    "taskflow_worker",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=["tasks.example_tasks"]  # Liste des modules contenant vos tâches
)

# Configuration recommandée pour la fiabilité
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
)
