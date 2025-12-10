from app.server_mcp.server import mcp_server
from starlette.requests import JSONResponse
@mcp_server.custom_route(
    path="/mcp-status",
    methods=["GET"],
    tags={"custom_routes"},
    meta={
        "author": "Brayan Neciosup",    
        "version": "0.1.0",
        "date": "2025-12-08"
    },
    enabled=True,
)
async def mcp_status(request) -> JSONResponse:
    status =  {
        "status": "MCP Server is running",
        "version": "0.1.0",
        "author": "Brayan Neciosup"
    }
    return JSONResponse(content=status)