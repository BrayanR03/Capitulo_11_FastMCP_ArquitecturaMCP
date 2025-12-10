from app.server_mcp.server import mcp_server
from app.server_mcp.tools.data_engineer_tools import *
from app.server_mcp.resources.data_engineer_resources import *
from app.server_mcp.prompts.data_engineer_prompts import *

if __name__ == "__main__":
    mcp_server.run(transport="http", host="0.0.0.0", port=8000)