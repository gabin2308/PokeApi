import { createBrowserRouter } from "react-router-dom";
import ListePokemon from "./pages/ListePokemon";
import DetailPokemon from "./pages/DetailPokemon";

export const router = createBrowserRouter([
  { path: "/",             element: <ListePokemon /> },
  { path: "/pokemon/:id", element: <DetailPokemon /> },
]);