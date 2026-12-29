from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da ferramenta"""

    TITLE: str = "DEVCORE"
    VERSION: str = "1.0"
    AUTHOR: str = "Zyandev"


settings = Settings()
