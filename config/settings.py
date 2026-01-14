import os
from dotenv import load_dotenv



load_dotenv()

class Settings: #позже добавить пайдентик
    '''Настройки приложения: токены, директории и т.д'''

    BOT_TOKEN = os.getenv("bot_token")





settings = Settings()