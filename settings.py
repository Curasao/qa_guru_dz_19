import os
from dotenv import load_dotenv
import pydantic

# Загрузить .env при импорте модуля
load_dotenv()

class Config(pydantic.BaseModel):
    user_name: str | None = os.getenv('USER_NAME')
    access_key: str | None = os.getenv('ACCESS_KEY')
    remote_url: str | None = os.getenv('REMOTE_URL')

config = Config()
