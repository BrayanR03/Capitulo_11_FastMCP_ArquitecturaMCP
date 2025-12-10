from app.server_mcp.server import mcp_server
from pathlib import Path
import os

@mcp_server.resource(
    uri="resource://datasets/",
    title="Data Engineer Resources",
    description="Lista de datasets de ventas disponibles.",
    tags={"resources"},
    meta={
        "author": "Brayan Neciosup", 
        "version": "0.1.0",
        "date": "2025-12-08"
    },
    enabled=True,
    mime_type="application/json"
)
async def resources_datasets() -> dict:
    
    root_dir = Path(__file__).parents[2]
    datasets_dir = root_dir / "assets"
    
    return {
        "datasets": [
            {
                "name": dataset,
                "path": os.path.join(datasets_dir, dataset),
                "size": dataset.__sizeof__()
            }
            for dataset in os.listdir(datasets_dir)
        ]
    }