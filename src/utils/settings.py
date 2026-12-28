from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DB_CONNECTION: str #attribute for database connection string used in env file
    SECRET_KEY: str
    ALGORITHM: str
    EXP_TIME: int


settings = Settings()

print(settings.DB_CONNECTION)