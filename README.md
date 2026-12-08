# HairBook — Containerization_EXAMEN

Application web de gestion d'un salon de coiffure (projet du module 164), conteneurisée avec Docker pour le module 347.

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
| Conteneurs | Docker, Docker Compose (fichiers `compose.dev.yaml` et `compose.prod.yaml`) |
| Outil BD (dev) | Adminer |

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
| Accès BD | Port `3307` ouvert + Adminer sur `8080` | BD non exposée, mot de passe différent |
| Image | `<compte>/hairbook:dev` | `<compte>/hairbook:prod` |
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

1. **Variables d'environnement** : ouvrir http://localhost:5556/env et http://localhost:8000/env
   → `APP_ENV` / `DEBUG_FLASK` différents. Le bandeau jaune et le pied de page (`env : DEV` / `env : PROD`) sont visibles sur toutes les pages.
2. **Chargement du code** : modifier un fichier (ex. `APP_FILMS_164/templates/home.html`) puis rafraîchir
   → visible tout de suite en DEV, aucun changement en PROD.
   `docker compose -f compose.dev.yaml logs web` affiche `Detected change ... reloading`.
3. **Accès BD** : Adminer http://localhost:8080 (serveur `db`, user `root`, mdp `root`) ou un client SQL sur `localhost:3307`
   → fonctionne en DEV ; en PROD aucun port BD n'est ouvert (`docker compose -f compose.prod.yaml ps`).

### Identifiants

- DEV : BD `root` / `root`
- PROD : BD `root` / `Pr0d_HairBook!` (modifiable via la variable `PROD_DB_PASSWORD`)

### Docker Hub

```powershell
$env:DOCKERHUB_USER="<compte>"
docker compose -f compose.dev.yaml build;  docker compose -f compose.dev.yaml push web
docker compose -f compose.prod.yaml build; docker compose -f compose.prod.yaml push web
```

Seule l'image `hairbook` est publiée ; `mariadb` et `adminer` sont des images officielles référencées directement.
