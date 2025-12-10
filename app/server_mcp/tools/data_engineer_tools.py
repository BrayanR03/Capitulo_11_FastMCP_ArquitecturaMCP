from app.server_mcp.server import mcp_server
import polars as pl
@mcp_server.tool(
    name="estadistica_descriptiva",
    description="Calcula estadisticas descriptivas de un dataframe.",
    tags={"tools"},
    meta={
        "author": "Brayan Neciosup",
        "version": "0.1.0",
        "date": "2025-12-08"
    },
    enabled=True
)
async def estadistica_descriptiva(path_dataset:str)->dict:
    """
    Docstring para estadistica_descriptiva
    
    Función que calcula estadísticas descriptivas de un DataFrame
    """
    df = pl.read_excel(source=path_dataset, sheet_name="Hoja1")
    return df.describe().to_dict(as_series=False)