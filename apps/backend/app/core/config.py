from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional

class Settings(BaseSettings):
    database_url: Optional[str] = Field(None, alias="DATABASE_URL")

    postgres_user: str = Field("smartdash", alias="POSTGRES_USER")
    postgres_password: str = Field("smartdash", alias="POSTGRES_PASSWORD")
    postgres_db: str = Field("smartdash", alias="POSTGRES_DB")
    postgres_host: str = Field("db", alias="POSTGRES_HOST")
    postgres_port: int = Field(5432, alias="POSTGRES_PORT")

    jwt_secret: str = Field("devsupersecretkey", alias="JWT_SECRET")
    jwt_algorithm: str = Field("HS256", alias="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(60, alias="ACCESS_TOKEN_EXPIRE_MINUTES")

    data_storage_path: str = Field("/data", alias="DATA_STORAGE_PATH")

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()