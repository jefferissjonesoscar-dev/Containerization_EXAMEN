"""Initialisation des variables d'environnement
    Auteur : OM 2023.03.21 Indispensable pour définir les variables indispensables dans tout le projet.
"""
import sys

from environs import Env
from flask import Flask

try:
    try:
        obj_env = Env()
        obj_env.read_env()
        HOST_MYSQL = obj_env("HOST_MYSQL")
        USER_MYSQL = obj_env("USER_MYSQL")
        PASS_MYSQL = obj_env("PASS_MYSQL")
        PORT_MYSQL = int(obj_env("PORT_MYSQL"))
        NAME_BD_MYSQL = obj_env("NAME_BD_MYSQL")
        NAME_FILE_DUMP_SQL_BD = obj_env("NAME_FILE_DUMP_SQL_BD")

        ADRESSE_SRV_FLASK = obj_env("ADRESSE_SRV_FLASK")
        # obj_env.bool : "false" doit vraiment donner False (sinon la chaîne "false" est "vraie" en Python)
        DEBUG_FLASK = obj_env.bool("DEBUG_FLASK", False)
        PORT_FLASK = obj_env.int("PORT_FLASK")
        SECRET_KEY_FLASK = obj_env("SECRET_KEY_FLASK")
        # Environnement d'exécution (dev ou prod), défini par l'image Docker / le fichier compose
        APP_ENV = obj_env("APP_ENV", "dev")

        # OM 2022.04.11 Début de l'application
        app = Flask(__name__, template_folder="templates")
        if DEBUG_FLASK:
            print("app.url_map ____> ", app.url_map)

        @app.context_processor
        def inject_app_env():
            # Rend APP_ENV et DEBUG_FLASK disponibles dans tous les templates (bandeau DEV)
            return {"app_env": APP_ENV, "debug_flask": DEBUG_FLASK}

        @app.route("/env")
        def afficher_env():
            # Page de vérification de l'environnement (aucun secret affiché)
            return {"APP_ENV": APP_ENV, "DEBUG_FLASK": DEBUG_FLASK,
                    "HOST_MYSQL": HOST_MYSQL, "NAME_BD_MYSQL": NAME_BD_MYSQL}

    except Exception as erreur:
        print(f"45677564530 init application variables d'environnement ou avec le fichier (son nom, son contenu)\n"
              f"{__name__}, "
              f"{erreur.args[0]}, "
              f"{repr(erreur)}, "
              f"{type(erreur)}")
        sys.exit()

    """
        Tout commence ici. Il faut "indiquer" les routes de l'applicationn.    
        Dans l'application les lignes ci-dessous doivent se trouver ici... soit après l'instanciation de la classe "Flask"
    """
    from APP_FILMS_164.database import database_tools
    from APP_FILMS_164.erreurs import msg_avertissements
    from APP_FILMS_164.demos_om_164 import routes_demos

    from APP_FILMS_164.clients import gestion_clients_crud
    from APP_FILMS_164.coiffeurs import gestion_coiffeurs_crud
    from APP_FILMS_164.prestations import gestion_prestations_crud
    from APP_FILMS_164.rendez_vous import gestion_rendez_vous_crud

except Exception as Exception_init_app_films_164:
    print(f"4567756434 Une erreur est survenue {type(Exception_init_app_films_164)} dans"
          f"__init__ {Exception_init_app_films_164.args}")
    sys.exit()
