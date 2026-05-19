import sqlite3
import json
import os

from flask import current_app, g
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
BASE_DIR = os.path.dirname(__file__)

schema_path = os.path.join(BASE_DIR, "schema.sql")
pokemon_data_path = os.path.join(ROOT_DIR,"app","static", "data", "pokemons.json")
pokemon_images_path = os.path.join(ROOT_DIR,"app","static", "img", "pokemons")


def get_db():

    if "db" not in g:

        g.db = sqlite3.connect(
            current_app.config["DATABASE"],
            detect_types=sqlite3.PARSE_DECLTYPES
        )

        g.db.row_factory = sqlite3.Row

    return g.db


def close_db(e=None):

    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db():

    from app import app

    with app.app_context():

        os.makedirs(
            os.path.dirname(app.config["DATABASE"]),
            exist_ok=True
        )

        db = get_db()

        

        # Création des tables
        with open(schema_path, "r", encoding="utf-8") as f:
            db.executescript(f.read())

        # Chargement du JSON
        with open(pokemon_data_path, "r", encoding="utf-8") as f:
            pokemons = json.load(f)

        # Chargement des images
        for filename in os.listdir(pokemon_images_path):
            name, ext = os.path.splitext(filename)
            if ext.lower() == ".png" and name.isdigit():
                pokemon_number = int(name)  # gère aussi les noms comme "001.png"
                image_url = f"/static/img/pokemons/{filename}"
                db.execute(
                    "INSERT INTO images (pokemon_number, url) VALUES (?, ?)",
                    (pokemon_number, image_url)
                )

        cur = db.cursor()

        for p in pokemons:

            cur.execute(
                """
                INSERT INTO pokemons (
                    Name,
                    Type_1,
                    Generation,
                    Attack,
                    Defense,
                    Sp_Atk,
                    Sp_Def,
                    Speed,
                    HP
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    p["Name"],
                    p["Type_1"],
                    p["Generation"],
                    p["Attack"],
                    p["Defense"],
                    p["Sp_Atk"],
                    p["Sp_Def"],
                    p["Speed"],
                    p["HP"]
                )
            )

        db.commit()

        app.teardown_appcontext(close_db)