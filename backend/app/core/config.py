from pydantic import SecretStr, model_validator
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):

    # Cloud database configuration
    DATABASE_URL: SecretStr | None = None

    # Local database configuration
    DB_HOST: str = "127.0.0.1"
    DB_PORT: int = 5432
    DB_NAME: str = "appzeon_db"
    DB_USER: str = "appzeon_user"
    DB_PASSWORD: str = ""

    # JWT configuration
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
    )

    @property
    def use_cloud_database(self) -> bool:
        return bool(
            self.DATABASE_URL
            and self.DATABASE_URL.get_secret_value().strip()
        )

    @model_validator(mode="after")
    def validate_database_configuration(self):
        if not self.use_cloud_database and not self.DB_PASSWORD:
            raise ValueError(
                "DB_PASSWORD is required for local PostgreSQL."
            )
        return self


settings = Settings()
