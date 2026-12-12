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
dp = Dispatcher()
async def main():
    bot = Bot(BOT_TOKEN)
    dp.include_router(join)
    dp.include_router(info)
    # dp.include_router(start)
    # dp.include_router(prezident)
    # dp.include_router(car)
    # dp.include_router(AdminGroup)
    # dp.include_router(group)
    # dp.include_router(private)
    # dp.include_router(adminfilter)
    # dp.include_router(formatting)
    # dp.include_router(time)
    # dp.include_router(message)
    # dp.include_router(admin)
    # dp.include_router(me)
    # dp.include_router(kuchuk)
    # dp.include_router(random_kuchuk)
    # dp.include_router(random_mushuk)
    # dp.include_router(mushuk)
    # dp.include_router(ChatPhoto)
    # dp.include_router(ChatMember)
    # dp.include_router(contact)
    # dp.include_router(test)
    # dp.include_router(AntiRek)
    # dp.include_router(anketa)
    # dp.include_router(tugma)
    # dp.include_router(animation)
    # dp.include_router(shared)
    # dp.include_router(Tour)
    # dp.include_router(Inline_gif)
    # dp.include_router(Inline_photo)
    # dp.include_router(Inline_contact)
    # dp.include_router(Inline_location)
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
