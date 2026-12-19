# ========Stage 1==========
# Étape commune "base" à partir de l'image officielle Python 3.12 slim
FROM python:3.12-slim AS base

# Affiche les logs Python immédiatement dans "docker logs"
ENV PYTHONUNBUFFERED=1

# Définit le dossier de travail dans le conteneur
WORKDIR /app

# Copie la liste des dépendances
COPY requirements.txt .

# Installe les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Indique le port écouté par Flask
EXPOSE 5556

# =======STAGE 2===========
# Étape "dev" construite à partir de "base"
FROM base AS dev

# Active l'environnement dev et le debug Flask
ENV APP_ENV=dev \
    DEBUG_FLASK=true

# Copie le code source dans l'image
COPY . .

# Lance l'application au démarrage du conteneur
CMD ["python", "run_mon_app.py"]

# Étape "prod" construite à partir de "base"
FROM base AS prod

# Active l'environnement prod et désactive le debug Flask
ENV APP_ENV=prod \
    DEBUG_FLASK=false

# Copie le code source dans l'image
COPY . .

# Lance l'application au démarrage du conteneur
CMD ["python", "run_mon_app.py"]
