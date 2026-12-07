# Image de base officielle Python 3.12 (version légère "slim")
FROM python:3.12-slim

# Environnement de l'image ("dev" ou "prod") et debug Flask : valeurs passées par le fichier compose au build
ARG APP_ENV=prod
ARG DEBUG_FLASK=false

# Les ARG deviennent des variables d'environnement du conteneur => l'image dev et l'image prod sont différentes
# PYTHONUNBUFFERED : les logs Python s'affichent tout de suite dans "docker logs"
ENV APP_ENV=${APP_ENV} \
    DEBUG_FLASK=${DEBUG_FLASK} \
    PYTHONUNBUFFERED=1

# Dossier de travail dans le conteneur
WORKDIR /app

# Installation des dépendances (copiées avant le code pour profiter du cache Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source (filtré par .dockerignore)
COPY . .

# Port écouté par Flask dans le conteneur
EXPOSE 5556

# Commande lancée au démarrage du conteneur
CMD ["python", "run_mon_app.py"]
