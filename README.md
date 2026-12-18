# HairBook — Containerization_EXAMEN

Application web de gestion d'un salon de coiffure (projet du module 164), conteneurisée avec Docker pour le module 347.

**Équipe :** Rayan Guerid & Oscar Jefferiss-Jones — Module 347, EPSIC 2026-2027

## Fonctionnalités

- **Clients** : afficher, ajouter, modifier, supprimer
- **Coiffeurs** : afficher, ajouter, modifier, supprimer
- **Prestations** (coupes, soins…) : afficher, ajouter, modifier, supprimer
- **Rendez-vous** : afficher, prendre, modifier, annuler un rendez-vous (client + coiffeur + prestation)
- Tri des listes et formulaires validés (Flask-WTF)
- Page `/env` qui affiche l'environnement courant (dev / prod)

## Technologies

| Couche | Technologie |
|---|---|
| Back-end | Python 3.12, Flask 3, Flask-WTF / WTForms, PyMySQL, environs |
| Front-end | Templates Jinja2, Bootstrap 5 |
| Base de données | MariaDB 11.4 (image officielle) |
| Conteneurs | Docker (Dockerfile multi-stage `dev` / `prod`), Docker Compose (`compose.dev.yaml` et `compose.prod.yaml`) |

## Architecture Docker

Chaque environnement lance **2 conteneurs**, reliés par le réseau interne créé par Docker Compose (l'application joint la base avec le nom de service `db`).

| Conteneur | Image | Rôle | Port(s) PC → conteneur | Volume(s) |
|---|---|---|---|---|
| `web` (dev) | `ryserx5/hairbook:dev` — construite par nous (étape `dev` du Dockerfile) | Application Flask | `5556 → 5556` | `.:/app` (code source monté depuis le PC) |
| `db` (dev) | `mariadb:11.4` — image officielle | Base de données | `3307 → 3306` | `db_data_dev` (données) + script SQL d'initialisation |
| `web` (prod) | `ryserx5/hairbook:prod` — construite par nous (étape `prod` du Dockerfile) | Application Flask | `8000 → 5556` | aucun : code figé dans l'image |
| `db` (prod) | `mariadb:11.4` — image officielle | Base de données | aucun : BD non exposée | `db_data_prod` (données) + script SQL d'initialisation |

Fichiers Docker du dépôt :

- `Dockerfile` : étape commune `base` (Python 3.12 + dépendances), puis une étape `dev` et une étape `prod`
- `.dockerignore` : fichiers exclus de l'image (`.git`, `.env`, `.vscode`, `__pycache__`, PDF, `Extras/`…)
- `compose.dev.yaml` : environnement de développement (projet `hairbook-dev`)
- `compose.prod.yaml` : environnement de production (projet `hairbook-prod`)

## Installation

Prérequis : [Docker Desktop](https://www.docker.com/products/docker-desktop/) installé et démarré, Git.

```powershell
git clone https://github.com/jefferissjonesoscar-dev/Containerization_EXAMEN.git
cd Containerization_EXAMEN
docker compose -f compose.prod.yaml up -d --build   # ou compose.dev.yaml pour le dev
```

La base de données est créée et remplie automatiquement au premier lancement (script `APP_FILMS_164/database/GUERID_RAYAN_DEVA1A_HAIRBOOK_164_2024.SQL`).
Ouvrir ensuite http://localhost:8000 (prod) ou http://localhost:5556 (dev).

Arrêter : `docker compose -f compose.prod.yaml down` (ajouter `-v` pour supprimer aussi les données de la BD).

## Environnements : DEV et PROD

| Caractéristique | DEV (`compose.dev.yaml`) | PROD (`compose.prod.yaml`) |
|---|---|---|
| Chargement du code | Code monté depuis le PC (`.:/app`), rechargement auto | Code figé dans l'image |
| Debug Flask | `DEBUG_FLASK=true` : debugger + reloader, bandeau jaune « ENVIRONNEMENT DEV » | `DEBUG_FLASK=false`, pas de bandeau |
| Accès BD | Port `3307` ouvert sur le PC (client SQL possible) | BD non exposée, mot de passe différent |
| Image | `ryserx5/hairbook:dev` | `ryserx5/hairbook:prod` |
| URL | http://localhost:5556 | http://localhost:8000 |

### Lancement

```powershell
# DEV
docker compose -f compose.dev.yaml up -d --build
# PROD
docker compose -f compose.prod.yaml up -d --build
```

Les deux peuvent tourner en même temps (ports différents).

### Vérifier les différences

1. **Variables d'environnement / debug** : ouvrir http://localhost:5556/env et http://localhost:8000/env
   → DEV : `"APP_ENV": "dev"`, `"DEBUG_FLASK": true` — PROD : `"APP_ENV": "prod"`, `"DEBUG_FLASK": false`.
   Le bandeau jaune « ENVIRONNEMENT DEV » n'apparaît qu'en DEV, et le pied de page affiche `env : DEV` ou `env : PROD` sur toutes les pages.
   Dans les logs (`docker compose -f compose.dev.yaml logs web` / `compose.prod.yaml`) : `Debug mode: on` en DEV, `Debug mode: off` en PROD.
2. **Chargement du code** : modifier un texte dans `APP_FILMS_164/templates/home.html` (à l'intérieur du bloc `{% block body %}`), enregistrer puis rafraîchir la page d'accueil
   → le changement est visible tout de suite sur http://localhost:5556 (DEV), aucun changement sur http://localhost:8000 (PROD).
   Si on modifie un fichier Python (`.py`), les logs DEV affichent `Detected change in '...', reloading` (redémarrage automatique de Flask).
3. **Accès BD** : dans PowerShell, `Test-NetConnection localhost -Port 3307`
   → `TcpTestSucceeded : True` quand le DEV tourne (on peut s'y connecter avec un client SQL : hôte `localhost`, port `3307`, user `root`, mdp `root`).
   En PROD, aucun port BD n'est publié : `docker compose -f compose.prod.yaml ps` affiche `3306/tcp` sans `->`, la BD n'est joignable que par l'application.

### Identifiants

- DEV : BD `root` / `root`
- PROD : BD `root` / `Pr0d_HairBook!` (modifiable via la variable `PROD_DB_PASSWORD`)
- Application : pas de compte, aucune connexion nécessaire

### Docker Hub

Seule l'image `hairbook` (construite par nous) est publiée, avec un tag par environnement ; `mariadb` est une image officielle référencée directement.

- Dépôt public : https://hub.docker.com/r/ryserx5/hairbook
- Image DEV : `ryserx5/hairbook:dev` — https://hub.docker.com/r/ryserx5/hairbook/tags?name=dev
- Image PROD : `ryserx5/hairbook:prod` — https://hub.docker.com/r/ryserx5/hairbook/tags?name=prod

Récupérer les images sans les construire :

```powershell
docker pull ryserx5/hairbook:dev
docker pull ryserx5/hairbook:prod
```

Republier après une modification (compte `ryserx5`, après `docker login`) :

```powershell
docker compose -f compose.dev.yaml build web;  docker compose -f compose.dev.yaml push web
docker compose -f compose.prod.yaml build web; docker compose -f compose.prod.yaml push web
```
