from aiogram import Router, filters, types, Bot
from .force_join import check, majburiy
rt = Router()

holat = []


@rt.message(filters.Command("info"))
async def info(msg: types.Message, bot: Bot):
    holat = await check(msg, bot)
    if not holat:
        n = "bizning barcha kamandalarimiz:\n"
        n += "/time\n"
        n += "/info\n"
        n += "/car\n"
        n += "/test\n"
        n += "/prezident\n"
        n+="/answer\n"
        n+="/answer_photo\n"
        n+="/answer_location\n"
        n+="/answer_poll\n"
        n+="/answer_dice\n"
        n+="/delete\n"
        n+="/admin\n"
        n+="/forward\n"
        n+="/me\n"
        n+="/kuchuk\n"
        n+="/mushuk\n"
        n+="random_mushuk\n"
        n+="random_kuchuk\n"
        n += "/anketa\n"
        await msg.answer(n)
    else:
        await msg.answer("Barcha kanallarga obuna bo'ling")
        for i in holat:
            await msg.answer(f"Join: {i}")
