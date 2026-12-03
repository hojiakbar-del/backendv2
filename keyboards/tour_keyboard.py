from aiogram.utils.keyboard import ReplyKeyboardBuilder
transportlar = [
    "mashina",
    "samalyot",
    "poyezd"
]
transport_darajalari = [
    "ekanom",
    "biznes",
    "premium"
]
qaytish_v = [
    "qaytaman",
    "qaytmiman"
]
manzillar = [
    "andijon",
    "buxoro",
    "farg'ona",
    "jizzax",
    "xorazm",
    "namangan",
    "navoiy",
    "qashqadaryo",
    "samarqand",
    "sirdaryo",
    "surxondaryo",
    "toshkent"
]
def tur_transport():
    b = ReplyKeyboardBuilder()
    for i in transportlar:
        b.button(text=i)
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def tur_transport_darajasi():
    b = ReplyKeyboardBuilder()
    for i in transport_darajalari:
        b.button(text=i)
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def tur_qaytish():
    b = ReplyKeyboardBuilder()
    for i in qaytish_v:
        b.button(text=i)
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)
def tur_manzil():
    b = ReplyKeyboardBuilder()
    for i in manzillar:
        b.button(text=i)
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
def tur_nomer():
    b = ReplyKeyboardBuilder()
    b.button(text="raqam", request_contact=True)
    return b.as_markup(resize_keyboard=True)
