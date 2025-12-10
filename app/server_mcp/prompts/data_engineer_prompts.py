from app.server_mcp.server import mcp_server

@mcp_server.prompt(
    name="Prompt Estadistica Descriptiva",
    tags={"prompts"},
    enabled=True,
    meta={
        "author": "Brayan Neciosup",
        "version": "0.1.0",
        "date": "2025-12-08"
    }
)
async def prompt_estadistica_descriptiva(anio_dataset: int) -> str:
    return f"""
        Calcula las estadisticas descriptivas del dataset de ventas del anio {anio_dataset}.
    """