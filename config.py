from pydantic_settings import BaseSettings, SettingsConfigDict
import os

# Define o diretório de dados persistentes
# Na Railway, será algo como /data. Localmente, será um diretório 'data' no projeto.
DATA_DIR = os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "data")
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

DATABASE_PATH = os.path.join(DATA_DIR, "users.db")

class Settings(BaseSettings):
    """
    Configurações da aplicação, lidas de variáveis de ambiente ou de um arquivo .env.
    """
    DATABASE_URL: str = f"sqlite:///{DATABASE_PATH}"
    
    # O model_config é usado para carregar de um arquivo .env em desenvolvimento
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding='utf-8')

settings = Settings()
