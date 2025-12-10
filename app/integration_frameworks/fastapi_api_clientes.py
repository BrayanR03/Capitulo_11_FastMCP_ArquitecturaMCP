from fastmcp import FastMCP
import httpx
from pathlib import Path
from fastmcp.server.openapi import RouteMap,MCPType
from app.core.config import settings

openapi_cliente = httpx.AsyncClient(
    base_url=settings.API_CLIENTES_URL
)

openapi_spec = httpx.get(settings.API_CLIENTES_URL_SPECIFICATION).json()

mcp_server_clientes = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=openapi_cliente,
    name="API-Clientes-MCP",
    route_maps=[
        RouteMap(
            methods=["GET"],
            pattern=r".*",
            mcp_type=MCPType.RESOURCE
        )
    ]
)

