from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Central place for application configuration.
    Values can come from:
    1. Environment variables
    2. A local .env file
    3. The defaults below
    """
    app_name: str="Production Streaming LLM API"
    environment: str="development"
    #Client must send this API key
    api_key:str="course-secret"
    llm_model:str="demo-model"
    rate_limit:int=10
    rate_window_seconds:int=10
    #Load variables from .env file
    model_config=SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings=Settings()