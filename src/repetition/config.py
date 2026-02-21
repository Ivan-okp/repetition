from pathlib import Path
from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__)

class Setting(BaseSettings):
    db_url: str = f"sqlite+aiosqlite:///./repetition"
    db_echo: bool = True

settings = Setting()
