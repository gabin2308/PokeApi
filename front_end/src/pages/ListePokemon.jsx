import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { pokemonService } from "../services/pokemonService";

export default function ListePokemon() {
  const [pokemons, setPokemons] = useState([]);
  const [loading, setLoading]   = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    pokemonService.getAll()
      .then(setPokemons)
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p>Chargement...</p>;

  return (
    <div className="liste">
      {pokemons.map(p => (
        <div
          key={p.number}
          className="card"
          onClick={() => navigate(`/pokemon/${p.number}`)}
        >
          <h3>#{p.number} — {p.name}</h3>
          <span>{p.type_1}</span>
        </div>
      ))}
    </div>
  );
}