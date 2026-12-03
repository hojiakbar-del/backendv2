from aiogram import types, filters, Router
rt = Router()

# @rt.message()
# async def start(msg: types.Message):
#     #print(msg.photo[-1].file_id)
    # print(msg.animation.file_id)
@rt.inline_query()
async def inline_hand(inline: types.InlineQuery):
    msg = inline.query
    results= [
        types.InlineQueryResultPhoto(
            id="1",
            photo_url="AgACAgIAAxkBAAID2GsQRe3tAx_RrxBA1E7LwyGiZWq6AAK1JWsb6-eASGk7_XF90ONDAQADAgADeAADPQQ",
            thumbnail_url="AgACAgIAAxkBAAI-0WsOXA4pfe7uYnGT9t1vS85YFi4fAALSIWsbMHtwSLY_cYcpNjOUAQADAgADeAADPQQ",
            title="Banana",
            description="bu rasm juda zo'r",
            caption="photo test 1",
        ),
        types.InlineQueryResultPhoto(
            id="2",
            photo_url="AgACAgIAAxkBAAID2msQRgMVgIIxnJ3pI6kJbTBnF-qkAAK2JWsb6-eASJ8JUyS0pDC0AQADAgADeAADPQQ",
            thumbnail_url="AgACAgIAAxkBAAI-1GsOXHxvjFLPRu5Li6HEe-zQjzEWAALUIWsbMHtwSOifUXezxf_VAQADAgADeAADPQQ",
            title="Anor",
            description="bu rasm juda nordon",
            caption="photo test 2",
    ),
        types.InlineQueryResultGif(
            id="3",
            gif_url="CgACAgQAAxkBAAID02sQQlPq6MIjvokiW8AAAaNJv1PLbAAC-gkAAj5gpFAPsM154ewCHT0E",
            thumbnail_url="CgACAgQAAxkBAAID02sQQlPq6MIjvokiW8AAAaNJv1PLbAAC-gkAAj5gpFAPsM154ewCHT0E",
            title="gif",
            caption="Janeeee!!!!"
        ),
        types.InlineQueryResultContact(
            id="5",
            phone_number="+998930476727",
            first_name="Hojiakbar",
            last_name="Omoniddinov",
        ),

    ]
    # ]
    await inline.answer(results=results, cache_time=1, is_personal=True)
