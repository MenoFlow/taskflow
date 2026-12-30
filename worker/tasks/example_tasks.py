import time
from celery_app import celery_app

@celery_app.task(name="tasks.send_welcome_email")
def send_welcome_email(user_email: str) -> dict:
    # Simulation d'un traitement long (ex: envoi d'email, génération PDF)
    time.sleep(3)
    print(f"Email de bienvenue envoyé à {user_email}")
    return {"status": "sent", "recipient": user_email}
