from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_title: str = "QRKot"
    database_url: str = "sqlite+aiosqlite:///./qrkot.db"
    secret: str = "SECRET_KEY_FOR_JWT"
    first_superuser_email: str = "admin@qrkot.ru"
    first_superuser_password: str = "admin123"

    @property
    def sync_database_url(self) -> str:
        return self.database_url.replace("+aiosqlite", "")

    class Config:
        env_file = ".env"


settings = Settings()
