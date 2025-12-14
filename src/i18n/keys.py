from enum import Enum


class STRINGS(str, Enum):
    HELLO = "hello"
    BOT_STARTED = "bot_started"


class PLURALS(str, Enum):
    APPLE = "apple"
    USER_COUNT = "user_count"
