from aiogram import Router, filters, types, Bot
from aiogram.exceptions import TelegramNetworkError
import asyncio
majburiy = [
    "-1003952877042",
    "-5322229644",
]
rt = Router()
@rt.message(filters.Command("start"))
async def check(msg: types.Message, bot: Bot):
    holat = []
    for i in majburiy:
        user = await check_member(
            bot,
            i,
            msg.from_user.id
        )
        if user.status in ["kicked", "left"]:
            holat.append(i)
        if user is None:
            # API bilan aloqa vaqtincha mavjud emas
            continue
    if holat:
        text = "Join these to use the bot:\n\n"
        for x in holat:
            if x =="-1003952877042":
                text+=f"\'Checking\'\n"
            elif x=="-5322229644":
                text+=f"\'Qonte\'\n"
            #text += f"• {x}\n"
        await msg.answer(text)
    if not holat:
        await msg.answer("xush kelibsiz, xurmatli foydalanuvchi")

async def check_member(bot, chat_id, user_id):
    for attempt in range(3):
        try:
            return await bot.get_chat_member(
                chat_id=chat_id,
                user_id=user_id,
                request_timeout=15
            )
        except TelegramNetworkError:
            if attempt == 2:
                return None

            await asyncio.sleep(2)
