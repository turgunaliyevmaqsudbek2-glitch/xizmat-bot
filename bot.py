import asyncio
import os
import random

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

BIZNES_NOMI = "Sifat Servis"

NARXLAR = (
    "💰 Xizmatlar va narxlar:\n\n"
    "• Telefon ekranini almashtirish: 250 000 so'm\n"
    "• Noutbuk tozalash va moy almashtirish: 150 000 so'm\n"
    "• Dastur o'rnatish (Windows, Office): 80 000 so'm\n"
    "• Virus tozalash: 60 000 so'm\n"
    "• Ma'lumotlarni tiklash: 200 000 so'm\n"
    "• Diagnostika: bepul"
)

VAQT = (
    "🕘 Ish vaqti:\n\n"
    "Dushanba – Shanba: 09:00 – 19:00\n"
    "Yakshanba: dam olish kuni"
)

YORDAM = (
    "Men quyidagilarni qila olaman:\n\n"
    "/start – salomlashish\n"
    "/narxlar – xizmatlar va narxlar\n"
    "/vaqt – ish vaqti\n"
    "/aksiya – bugungi chegirma\n"
    "/maslahat – foydali maslahat"
)
AKSIYALAR = [
    "🎉 Bugun virus tozalashga 20% chegirma!",
    "🎉 Noutbuk tozalash va moy almashtirishga 15% chegirma!",
    "🎉 Dastur o'rnatishga 10% chegirma!",
    "🎉 Ekran almashtirsangiz, himoya oynasi sovg'a!",
    "🎉 Ma'lumotlarni tiklashga 25% chegirma!",
]

MASLAHATLAR = [
    "💡 Muhim fayllaringizning nusxasini flesh yoki bulutda saqlang.",
    "💡 Noutbukni har 6–12 oyda changdan tozalating, kamroq qiziydi.",
    "💡 Notanish havolalarni bosmang, virusning asosiy yo'li shu.",
    "💡 Telefonni original zaryadlovchi bilan quvvatlang.",
    "💡 Dasturlarni muntazam yangilab turing, bu xavfsizlikni oshiradi.",
]

dp = Dispatcher()
menyu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💰 Narxlar"), KeyboardButton(text="🕘 Ish vaqti")],
        [KeyboardButton(text="🎉 Aksiya"), KeyboardButton(text="💡 Maslahat")],
    ],
    resize_keyboard=True  # Tugmalarni ekranga moslab ixcham qiladi
)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        f"Salom! {BIZNES_NOMI} botiga xush kelibsiz 👋",
        reply_markup=menyu
    )


@dp.message(Command("narxlar"))
async def narxlar(message: Message):
    await message.answer(NARXLAR)


@dp.message(Command("vaqt"))
async def vaqt(message: Message):
    await message.answer(VAQT)

@dp.message(Command("aksiya"))
async def aksiya(message: Message):
    await message.answer(random.choice(AKSIYALAR))


@dp.message(Command("maslahat"))
async def maslahat(message: Message):
    await message.answer(random.choice(MASLAHATLAR))

@dp.message(F.text == "💰 Narxlar")
async def tugma_narxlar(message: Message):
    await message.answer(NARXLAR)

@dp.message(F.text == "🕘 Ish vaqti")
async def tugma_vaqt(message: Message):
    await message.answer(VAQT)

@dp.message(F.text == "🎉 Aksiya")
async def tugma_aksiya(message: Message):
    await message.answer(random.choice(AKSIYALAR))

@dp.message(F.text == "💡 Maslahat")
async def tugma_maslahat(message: Message):
    await message.answer(random.choice(MASLAHATLAR))
@dp.message()
async def boshqa(message: Message):
    await message.answer(f"Kechirasiz, bu xabarni tushunmadim.\n\n{YORDAM}")


async def main():
    bot = Bot(token=os.getenv("BOT_TOKEN"))
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())