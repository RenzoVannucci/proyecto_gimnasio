from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Proyecto Gimnasio"
    PROJECT_VERSION: str = "0.1.0"
    DESCRIPTION: str = "Backend de FastAPI para el proyecto gimnasio."

    class Config:
        env_file = ".env"


settings = Settings()
