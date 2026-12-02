from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    OPEN_AI_API_KEY: str
    ANTHROPIC_API_KEY: str
    DEFAULT_PROVIDER: str
    OPEN_AI_MODEL: str
    ANTHROPIC_MODEL: str
    DEFAULT_PROMPT: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()