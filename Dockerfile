## Dockerfile para Project MCP usando UV

## IMAGEN BASE DE PYTHON SLIM
FROM python:3.11-slim

## INSTALAR UV DESDE LA IMAGEN OFICIAL
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

## ESTABLECER EL DIRECTORIO DE TRABAJO
WORKDIR /project_mcp

## COPIAR ARCHIVOS DE DEPENDENCIAS
COPY pyproject.toml uv.lock ./

## INSTALAR DEPENDENCIAS USANDO UV
RUN uv sync --frozen --no-dev

## COPIAR EL CÓDIGO FUENTE DE LA APLICACIÓN
COPY . .

## EXPONER EL PUERTO 8000
EXPOSE 8000


CMD ["uv", "run", "main.py"]