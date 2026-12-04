from aiogram import types, filters, Router, F
from aiogram.types import InputTextMessageContent

rt = Router()


# @rt.message()
# async def start(msg: types.Message):
    # print(f"\t\tText: {msg.text|")


@rt.inline_query(F.query.lower() == "text")
async def inline_hand(inline: types.InlineQuery):
    msg = inline.query
    results= [
    types.InlineQueryResultArticle(
        id="342",
        title="Text message",
        description="Making sure use of InlineQueryResultArticle was correct",
        input_message_content=InputTextMessageContent(
        message_text="YOOOO, it's working",
        ),
    ),
    ]
    await inline.answer(results=results, cache_time=1, is_personal=True)
