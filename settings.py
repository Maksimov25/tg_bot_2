from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from pydantic import StrictStr, SecretStr, Field

load_dotenv()

class Settings(BaseSettings):
    API_KEY: SecretStr | None = Field(default=None)  # ключ пока может отсутствовать
    HOST_API_KEY: StrictStr
    BOT_TOKEN: SecretStr

