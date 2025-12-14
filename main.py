from src import MyApp
import asyncio


if __name__ == '__main__':
    app = MyApp()
    asyncio.run(app.run())
