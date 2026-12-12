from aiogram.utils.keyboard import ReplyKeyboardBuilder
subscriptions =[
    "pro_pack",
    "vip_month",

]

def obuna_turi():
    b = ReplyKeyboardBuilder()
    for i in subscriptions:
        b.button(text=i)
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)











