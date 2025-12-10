from fastmcp import FastMCP
import requests
from app.core.config import settings

mcp_server_secundario_pokemon = FastMCP(
    name="MCP Server Secundario Pokemon"
)

@mcp_server_secundario_pokemon.tool(
    name="informacion_pokemon",
    description="Proporciona información sobre un Pokémon específico.",
    tags={"server-secondario","tools"},
    enabled=True,
    meta={"version": "1.0", "author": "Brayan Neciosup"}
)
async def informacion_pokemon(pokemon_name: str) -> str:
    """
    Función que proporciona información sobre un Pokémon específico.
    """
    response = requests.get(f"{settings.API_POKEMON_URL}{pokemon_name.lower()}")
    if response.status_code == 200:
        data = response.json()
        informacion = f"El Pokémon {pokemon_name} tiene {data['height']} de altura y pesa {data['weight']}."
    else:
        informacion = f"No se encontró información para el Pokémon {pokemon_name}."
    return informacion