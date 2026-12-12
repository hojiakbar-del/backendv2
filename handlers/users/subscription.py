from aiogram import Router, types, filters
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove
from states.subscription_state import SubState
from keyboards.subscription_keyboard import (obuna_turi)
from aiogram import types, filters, Router, Bot, F
from config.settings import PROVIDER_TOKEN

rt = Router()

PRODUCTS = {
    "vip_month": {
        "title": "VIP Obuna (1 oy)",
        "description": "Yopiq kanal va qo'shimcha imkoniyatlar",
        "price": 500_000 * 100,
        "in_stock": True,
    },
    "pro_pack": {
        "title": "? Paket",
        "description": "Kengaytirilgan funksiyalar to'plami",
        "price": 1_500_000 * 100,
        "in_stock": True,
    },
}
@rt.message(filters.Command("buy"))
async def buy_hand(msg: types.Message, bot: Bot, state:FSMContext):
    await state.set_state(SubState.packs)
    await msg.answer("Pack tanlang", reply_markup=obuna_turi())
    if msg.text == "vip":
        product_id=msg.text
    else:
        product_id="pro_pack"
    prodoct=PRODUCTS[product_id]
    price = [
        types.LabeledPrice(
            label=prodoct["title"],
            amount=prodoct["price"]
        )
    ]
    await bot.send_invoice(
        chat_id=msg.chat.id,
        title=prodoct["title"],
        description=prodoct["description"],
        payload=product_id,
        provider_token=PROVIDER_TOKEN,
        currency="UZS",
        prices=price,
    ),


@rt.pre_checkout_query()
async def pre_hand(pre_checkout: types.PreCheckoutQuery):
    product_id = pre_checkout.invoice_payload
    prodoct = PRODUCTS.get(product_id)
    if not prodoct or not prodoct["in_stock"]:
        await pre_checkout.answer(
            ok=False,
            error_message="Kechirasiz, bu mahsulot hozir mavjud emas.",
        )
        return
    if pre_checkout.total_amount != prodoct["price"]:
        await pre_checkout.answer(
            ok=False,
            error_message="To'lov summasi noto'g'ri. Qayta urinib ko'ring.",
        )
        return
    await pre_checkout.answer(ok=True)

@rt.message(F.successful_payment)
async def success_hand(msg: types.Message):
    payment = msg.successful_payment
    product_id = payment.invoice_payload
    prodoct = PRODUCTS.get(product_id, {})
    await msg.answer(
        f"To'lov muvaffaqiyatli yakunlandi!\n"
        f"Mahsulot: {prodoct.get('title', product_id)}\n"
        f"Summa: {payment.total_amount} {payment.currency}\n"
        f"Telegram to'lov ID: {payment.telegram_payment_charge_id}"
    )
