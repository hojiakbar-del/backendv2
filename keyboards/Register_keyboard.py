from aiogram.utils.keyboard import ReplyKeyboardBuilder
def tugma():
    b= ReplyKeyboardBuilder()
    b.button(
        text="Raqamni ulashish☎️",request_contact=True,)
    return b.as_markup(resize_keyboard=True)









