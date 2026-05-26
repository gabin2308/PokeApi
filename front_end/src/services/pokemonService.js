const BASE_URL = "/api/pokemon";

export const pokemonService = {
  getAll: async () => {
    const res = await fetch(`${BASE_URL}/`);
    return res.json();
  },

  getById: async (id) => {
    const res = await fetch(`${BASE_URL}/${id}`);
    return res.json();
  },

  search: async ({ name, type_1, generation } = {}) => {
    const params = new URLSearchParams();
    if (name)       params.append("name", name);
    if (type_1)     params.append("type_1", type_1);
    if (generation) params.append("generation", generation);

    const res = await fetch(`${BASE_URL}/search?${params}`);
    return res.json();
  },
};
