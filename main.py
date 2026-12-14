import asyncio, logging
from aiogram import Bot, Dispatcher
from aiogram.exceptions import (
    TelegramNetworkError,
    TelegramUnauthorizedError,
)
from config.settings import BOT_TOKEN
from handlers.users.time import rt as time
from handlers.users.start import rt as start
from handlers.users.prezident import rt as prezident
from handlers.users.car import rt as car
from handlers.users.formatting import rt as formatting
from handlers.users.info import rt as info
from handlers.users.message import rt as message
from handlers.users.admin import rt as admin
from handlers.users.me import rt as me
from handlers.users.kuchuk import rt as kuchuk
from handlers.users.random_kuchuk import rt as random_kuchuk
from handlers.users.random_mushuk import rt as random_mushuk
from handlers.users.mushuk import rt as mushuk
from handlers.users.private import rt as private
from handlers.users.group import rt as group
from handlers.users.AdminGroup import rt as AdminGroup
from handlers.users.adminfilter import rt as adminfilter
# from handlers.users.contact import rt as contact
from handlers.users.ChatData import rt as ChatPhoto
from handlers.users.ChatMember import rt as ChatMember
from handlers.users.test import rt as test
from handlers.users.test import rt as AntiRek
from handlers.users.anketa import rt as anketa
from handlers.users.tugma import rt as tugma
from handlers.users.animation import rt as animation
from handlers.users.shared import rt as shared
from handlers.users.Tour import rt as Tour
from handlers.users.inline_gif import rt as Inline_gif
from handlers.users.inline_photo import rt as Inline_photo
from handlers.users.inline_contact import rt as Inline_contact
from handlers.users.inline_location import rt as Inline_location
from handlers.users.subscription import rt as subs
from handlers.users.force_join import rt as join
from handlers.users.register import rt as register
dp = Dispatcher()
async def main():
    bot = Bot(BOT_TOKEN)
    dp.include_routers(
        register,


    )

    await dp.start_polling(bot)
if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("bot to'xtatildi")
    except TelegramNetworkError:
        print("internetga ulanish yo'q")
    except TelegramUnauthorizedError:
        print("token xato!")
