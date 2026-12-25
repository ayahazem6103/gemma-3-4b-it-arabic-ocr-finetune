from functools import lru_cache
from huggingface_hub import login, whoami
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    HF_TOKEN : SecretStr = SecretStr("")
    GEMMA_MODEL_ID : str = "google/gemma-3-4b-it"
    DATASET_SAVE_PATH: str = ""

    

@lru_cache
def get_settings() -> Settings:
    """
    Creates an instance of the Settings class and loads environment variables.

    Returns:
    -------
    Settings
        The settings instance containing the loaded environment variables.
    """
    return Settings()




def huggingface_login():
    hf_token = get_settings().HF_TOKEN
    login(token=hf_token.get_secret_value())
    
    try:
        user = whoami()
        print(f"Successfully logged in HuggingFace as: {user['name']}")
    except Exception as e:
        print(f"HuggingFace Login verification failed: {e}")