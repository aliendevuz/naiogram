from aiogram.filters import Command
from aiogram import Bot, Dispatcher, types
import asyncio
from .navigation.NavGraph import NavGraph


class Application():
    def __init__(self, bot_token: str, nav_graph: NavGraph):
        if not bot_token:
            raise ValueError("BOT_TOKEN not found")
        self.bot : Bot = Bot(bot_token)
        self.dispatcher : Dispatcher = Dispatcher()
        self._running: bool = False
        self.nav_graph: NavGraph = nav_graph
    
    async def handle_start(self, message: types.Message):
        # User uchun welcome sahifani render qilamiz
        page = self.nav_graph  # NavGraphning root sahifasi
        rendered = await page.render(message.from_user.id, "self.i18n")
        await message.answer(rendered["text"])

    async def on_create(self):
        # Aiogram handlerlarni ro‘yxatdan o‘tkazish
        self.dispatcher.message.register(self.handle_start, Command("start"))

    async def on_destroy(self):
        pass

    async def run(self):
        self._running = True
        await self.on_create()
        try:
            await self.dispatcher.start_polling(self.bot)
        except (asyncio.CancelledError, KeyboardInterrupt):
            # stop polling first so background tasks won't try to use closed session
            stop = getattr(self.dispatcher, "stop_polling", None)
            if stop:
                try:
                    await stop()
                except Exception:
                    pass
            print("Bot has stopped by user!")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            await self.on_destroy()
            # try to close dispatcher storage if exists
            storage = getattr(self.dispatcher, "storage", None)
            if storage:
                try:
                    close = getattr(storage, "close", None)
                    if close:
                        await close()
                except Exception:
                    pass
            # close bot session safely
            session = getattr(self.bot, "session", None)
            if session and not getattr(session, "closed", False):
                await session.close()
