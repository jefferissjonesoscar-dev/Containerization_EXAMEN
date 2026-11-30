FROM python:3.12-slim

# Environnement cible de l'image : "dev" ou "prod" (passé par le fichier compose)
ARG APP_ENV=prod
# Debug Flask : true en dev, false en prod
ARG DEBUG_FLASK=false

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_ENV=${APP_ENV} \
    DEBUG_FLASK=${DEBUG_FLASK}

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd --create-home appuser && chown -R appuser /app
USER appuser

EXPOSE 5556

CMD ["python", "run_mon_app.py"]
