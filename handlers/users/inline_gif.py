from aiogram import types, filters, Router, F
rt = Router()


# @rt.message()
# async def start(msg: types.Message):
    # print(f"GIF file ID: {msg.animation.file_id}")


@rt.inline_query(F.query.lower()== "gif")
async def inline_hand(inline: types.InlineQuery):
    msg = inline.query
    results= [

        types.InlineQueryResultGif(
            id="3",
            gif_url="CgACAgQAAxkBAAID02sQQlPq6MIjvokiW8AAAaNJv1PLbAAC-gkAAj5gpFAPsM154ewCHT0E",
            thumbnail_url="CgACAgQAAxkBAAID02sQQlPq6MIjvokiW8AAAaNJv1PLbAAC-gkAAj5gpFAPsM154ewCHT0E",
            title="gif",
            caption="Janeeee!!!!"
        ),
    ]
    await inline.answer(results=results, cache_time=1, is_personal=True)
