from aiogram import Router, filters, types, F
rt = Router()


# @rt.message()
# async def start(msg: types.Message):
#     print(f"Lokatsiya kengligi: {msg.location.latitude}\n Lokatsiya uzunligi: {msg.location.longitude}")


@rt.inline_query(F.query.lower() == "location")
async def inline_hand(inline: types.InlineQuery):
    msg = inline.query
    results=[
    types.InlineQueryResultLocation(
        id="233",
        latitude=38.897957,
        longitude=-77.036560,
        title="Oq uy",

    ),
]
    await inline.answer(results=results, cache_time=1, is_personal=True)










