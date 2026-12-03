from aiogram import F, Router, filters, types
from keyboards.reply_keyboard import tugma

rt = Router()


@rt.message(filters.Command("tugma"))
async def tugma_handler(msg: types.Message):
    await msg.answer("xohlagan tugmangizni tanlang", reply_markup=tugma())


@rt.message(F.chat_shared.request_id == 11111)
async def tugma_handler2(msg: types.Message):
    data = msg.chat_shared
    print(data)

    kanal_id = data.chat_id
    title = data.title
    username = (data.username and f"@{data.username}") or "Yo'q"
    rasm = data.photo and data.photo[-1].file_id

    n = (
        f"kanal id: {kanal_id}\n"
        f"title: {title}\n"
        f"username: {username}\n"
    )


    ############################# Axlat #######################
    # n = ""
    # for c, user in enumerate(data.users):
    #     kanal_id = data.chat_id
    #     title = data.title
    #     username = f"@{data.username}"
    #     for x in (data.users):
    #         rasm = x.photo[-1].file_id
    #         n += f"{rasm}\n"
    #     n+=(
    #         f"kanal_id: {kanal_id}\n"
    #         f"title: {title}\n"
    #         f"username: {username}"
    #         f"rasm:"
    #     )

                                #####################


    await msg.answer(n)
    rasm and await msg.answer_photo(rasm)


@rt.message(F.chat_shared.request_id == 7075)
async def tugma_handler3(msg: types.Message):
    data = msg.chat_shared
    print(data)

    guruh_id = data.chat_id
    title = data.title
    username = (data.username and f"@{data.username}") or "Yo'q"
    rasm = data.photo and data.photo[-1].file_id

    n = (
        f"guruh id: {guruh_id}\n"
        f"title: {title}\n"
        f"username: {username}\n"
    )
    await msg.answer(n)
    rasm and await msg.answer_photo(rasm)

@rt.message(F.users_shared.request_id == 1212)
async def tugma_handler4(msg: types.Message):
    data = msg.users_shared
    print(data)

    bot = data.users[0]
    n = ""
    for c, user in enumerate(data.users, 1):
        bot_id = user.user_id
        first_name = user.first_name if user.first_name else "Nomi yo'q"
        username = f"@{user.username}" if user.username else "Yo'q"
        print(bot_id, first_name, username)
        n += (
            f"bot id: {bot_id}\n" 
            f"first name: {first_name}\n" 
            f"username: {username}\n"
        )
    rasm = bot.photo and bot.photo[-1].file_id

    await msg.answer(n)
    rasm and await msg.answer_photo(rasm)

@rt.message(F.chat_shared.request_id == 1313)
async def tugma_handler5(msg: types.Message):
    data = msg.chat_shared
    print(data)
    n = ""
    for c, user in enumerate(data.users, 1):
        users_id = user.user_id
        first_name = user.first_name or "Nomi yo'q"
        username = f"@{user.username}" if user.username else "Yo'q"
        n +=(
            f"{users_id }\n"
            f"first_name: {first_name }\n"
            f"username: {username}\n"
        )
        rasm = data.photo and data.photo[-1].file_id
    await msg.answer(n)
    rasm and await msg.answer_photo(rasm)