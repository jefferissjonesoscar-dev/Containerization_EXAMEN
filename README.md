# HairBook — Containerization_EXAMEN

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
