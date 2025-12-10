from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str
    APP_ENV: str
    API_PORT: int
    
    API_CLIENTES_URL: str
    API_POKEMON_URL: str
    API_CLIENTES_URL_SPECIFICATION: str
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        
settings = Settings()