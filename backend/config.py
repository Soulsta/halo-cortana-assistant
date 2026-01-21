from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Ollama
    ollama_model: str = "qwen2.5:14b"
    ollama_host: str = "http://localhost:11434"
    
    # Azure Speech
    azure_speech_key: str
    azure_speech_region: str = "westus"
    
    # Azure SQL
    azure_sql_server: str
    azure_sql_database: str
    azure_sql_username: str
    azure_sql_password: str
    
    # Azure Storage
    azure_storage_connection_string: str
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    class Config:
        env_file = ".env"
        case_sensitive = False

@lru_cache()
def get_settings():
    return Settings()
