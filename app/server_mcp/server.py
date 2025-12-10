from fastmcp import FastMCP

mcp_server = FastMCP(name="Data Engineer MCP Server", version="1.0.0")

## Composing Servers: Servidor MCP de Pokemon
from app.composing_servers.mcp_server_secundario import mcp_server_secundario_pokemon

mcp_server.mount(
    server=mcp_server_secundario_pokemon,prefix="mcp-server-pokemon"
)

## API Clientes: Integración con API-Clientes-MCP
from app.integration_frameworks.fastapi_api_clientes import mcp_server_clientes

mcp_server.mount(
    server=mcp_server_clientes,prefix="api-clientes-mcp"
)
