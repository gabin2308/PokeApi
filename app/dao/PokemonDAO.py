from app.database.initdb import get_db
from app.models.Pokemon import Pokemon
import json, sqlite3
from app import app
from flask import current_app


class PokemonSqliteDAO():
	"""
	Pokemon data access object dédié à SQLite
	"""

	def findAll(self):
		""" trouve tous les pokemons """
		conn = get_db()
		pokemons = conn.execute('SELECT * FROM pokemons').fetchall()
		pokemon_instances = list()
		for pokemon in pokemons:
			pokemon_instances.append(Pokemon(dict(pokemon)))
		conn.close()
		return pokemon_instances

	def findByNumber(self, number):
		""" trouve un pokemon par son nombre dans la base de données (ici le SQLite) """
		conn = get_db()
		print(number, type(number))
		pokemons = conn.execute("SELECT * FROM pokemons WHERE Number = ?", (str(number),) )
		for pokemon in pokemons:
			if pokemon["Number"] == number:
				conn.close()
				return Pokemon(dict(pokemon))
		conn.close()
		return pokemons[0]

	def findByType(self, ptype: str):
		""" trouve tous les pokemons ayant un type spécifique"""
		conn = get_db()
		pokemons = conn.execute("SELECT * FROM pokemons WHERE Type_1 = ?", (ptype,))
		pokemon_instances = list()
		for pokemon in pokemons:
			if pokemon["Type_1"] == ptype:
				pokemon_instances.append(Pokemon(dict(pokemon)))
		conn.close()
		return pokemon_instances
	

	# def _rowToPokemon(self, cursor, row):

	# 	data = dict(row)
	# 	data["image_url"] = self._get_image_url(data["Number"])
	# 	return Pokemon(data)
	
	# def _get_image_url(self, cursor, pokemon_number):
	# 	rows = cursor.execute("SELECT url FROM images WHERE pokemon_number = ?", (pokemon_number,)).fetchall()
		
	# 	return [row["url"] for row in rows]