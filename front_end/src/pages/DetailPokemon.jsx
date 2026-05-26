import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { pokemonService } from "../services/pokemonService";

export default function DetailPokemon() {
  const { id }    = useParams();
  const [pokemon, setPokemon] = useState(null);
  const navigate  = useNavigate();

  useEffect(() => {
    pokemonService.getById(id).then(setPokemon);
  }, [id]);

  if (!pokemon) return <p>Chargement...</p>;

  return (
    <div className="detail">
      <button onClick={() => navigate(-1)}>← Retour</button>
      <h1>#{pokemon.number} {pokemon.name}</h1>
      <p>Type : {pokemon.type_1}</p>
      <p>Génération : {pokemon.generation}</p>

      <h2>Stats</h2>
      <ul>
        <li>HP : {pokemon.hp}</li>
        <li>Attaque : {pokemon.attack}</li>
        <li>Défense : {pokemon.defense}</li>
        <li>Atk Spé : {pokemon.sp_atk}</li>
        <li>Déf Spé : {pokemon.sp_def}</li>
        <li>Vitesse : {pokemon.speed}</li>
      </ul>
    </div>
  );
}