from naiogram import Application
from naiogram.i18n.Text import Text
from .i18n.keys import PLURALS, STRINGS
from .config.config import BOT_TOKEN
from .navigation.primary import primary
from .i18n.i18n import Language, i18n


class MyApp(Application):
    def __init__(self):
        super().__init__(
            bot_token=BOT_TOKEN,
            nav_graph=primary
        )
        Text.set_i18n(i18n)
    
    async def on_create(self):
        await super().on_create()
        print(Text(STRINGS.BOT_STARTED))
        print(Text(STRINGS.BOT_STARTED, Language.UZ))

        print(Text(PLURALS.APPLE, Language.UZ, count=1))

        print(Text("1 ta olma"))

        # print(self.i18n.get(STRINGS.BOT_STARTED, Language.UZ))
    
    async def on_destroy(self):
        super().on_create()
        print("Bot to'xtatildi!")
