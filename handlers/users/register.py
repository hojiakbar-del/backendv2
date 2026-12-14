from aiogram import Router, types, filters, Bot
from aiogram.fsm import state
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove

from config.settings import ADMINS
from states.register_state import RegisterState
from keyboards.Register_keyboard import tugma

rt = Router()
@rt.message(filters.Command("register"))
async def register(msg: types.Message, state: FSMContext):
    await msg.answer("Ismingizni kiriting")
    await state.set_state(RegisterState.name)

@rt.message(RegisterState.name)
async def name(msg: types.Message, state: FSMContext):
    await state.update_data(ism=msg.text)
    await msg.answer("familyangizni kiriting")
    await state.set_state(RegisterState.surname)

@rt.message(RegisterState.surname)
async def surname(msg: types.Message, state: FSMContext):
    await state.update_data(familya=msg.text)
    await msg.answer("raqamni ulashish tugmasini bosing", reply_markup=tugma())
    await state.set_state(RegisterState.phone)

@rt.message(RegisterState.phone)
async def phone(msg: types.Message, state: FSMContext):
    await state.update_data(raqam=msg.contact.phone_number)
    await msg.answer("qiziqadigan faningiz / kelajakdagi kasbingizni kiriting",
                     reply_markup=ReplyKeyboardRemove(),)
    await state.set_state(RegisterState.interest)


@rt.message(RegisterState.interest)
async def interest(msg: types.Message, state: FSMContext, bot: Bot):
    await state.update_data(qiziqish=msg.text)
    data = await state.get_data()
    text = (
        "🆕 Yangi ro'yxatdan o'tish!\n\n"
        f"👤 Ism: {data['ism']}\n"
        f"👤 Familya: {data['familya']}\n"
        f"📞 Raqam: +{data['raqam']}\n"
        f"📚 Qiziqish: {data['qiziqish']}\n"
    )
    for x in ADMINS:
        await bot.send_message(chat_id=x, text=text)
    await msg.answer("Ma'lumotlaringiz adminga yuborildi, adminstartorlarimiz siz bilan boglanishadi.")
    await state.clear()






