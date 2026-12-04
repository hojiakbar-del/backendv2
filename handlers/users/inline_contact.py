from aiogram import Router, filters, types, F
rt = Router()


# @rt.message()
# async def start(msg: types.Message):
#     print(f"\t\tUser ID:{msg.contact.user_id}\n\t\tUser first name:{msg.contact.first_name}\n\t\tUser phone number:{msg.contact.phone_number}")


@rt.inline_query(F.query.lower() == "contact")
async def inline_hand(inline: types.InlineQuery):
    msg = inline.query
    results=[
    types.InlineQueryResultContact(
        id="9",
        phone_number="+998930476727",
        first_name="Hojiakbar",
        last_name="Omoniddinov",
    ),
]
    await inline.answer(results=results, cache_time=1, is_personal=True)










