from flask import Blueprint, jsonify, request
from app.services.PokemonService import PokemonService

class PokemonController():
    def __init__(self):
        self.blueprint = Blueprint("pokemon", __name__)
        self.service = PokemonService()
        self._register_routes()

    def _register_routes(self):
        # Définition des routes
        self.blueprint.add_url_rule("/", view_func=self.get_all, methods=["GET"])
        self.blueprint.add_url_rule("/<int:pokemon_id>", view_func=self.get_by_id, methods=["GET"])
        self.blueprint.add_url_rule("/search", view_func=self.search, methods=["GET"])

    def get_all(self):
        pokemons = self.service.get_all()
        return jsonify([p.to_dict() for p in pokemons])

    def get_by_id(self, pokemon_id):
        pokemon = self.service.getPokemonByNumber(pokemon_id)
        if pokemon:
            return jsonify(pokemon.to_dict())
        else:
            return jsonify({"error": "Pokemon not found"}), 404

    def search(self):
        name = request.args.get("name")
        type_1 = request.args.get("type_1")
        generation = request.args.get("generation")

        results = self.service.search(name=name, type_1=type_1, generation=generation)
        return jsonify([p.to_dict() for p in results])
    
ctrl = PokemonController()