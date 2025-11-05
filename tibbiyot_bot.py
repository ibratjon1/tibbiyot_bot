#!/usr/bin/env python3
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import asyncio

# SIZNING TOKENINGIZ — TO‘G‘RI JOYLASHTIRILDI
API_TOKEN = '8572702767:AAG3XvD0S_H9oFhsfrdpOAgh9GRRzZt5dBg'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Tugmalar (keyboard) — TO‘G‘RI USUL
def get_main_menu():
    keyboard = [
        [
            KeyboardButton(text="Bosh og‘rig‘i"),
            KeyboardButton(text="Isitma")
        ],
        [
            KeyboardButton(text="Yo‘tal"),
            KeyboardButton(text="Qorin og‘rig‘i")
        ]
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

# /start buyrug'i
@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    await message.answer(
        "Salom! Men Tibbiyot Botiman\n"
        "Quyidagi alomatlardan birini tanlang:",
        reply_markup=get_main_menu()
    )

# Tugma javoblari
@dp.message(lambda message: message.text == "Bosh og‘rig‘i")
async def headache(message: types.Message):
    await message.answer(
        "*Bosh og‘rig‘i uchun maslahat:*\n\n"
        "• Ko‘p suv iching (2-3 litr)\n"
        "• Dam oling, qorong‘i xonada yoting\n"
        "• Paratsetamol (500 mg) ichishingiz mumkin\n"
        "• Agar 3 kundan oshsa — doktorga boring!",
        parse_mode="Markdown"
    )

@dp.message(lambda message: message.text == "Isitma")
async def fever(message: types.Message):
    await message.answer(
        "*Isitma uchun maslahat:*\n\n"
        "• Paratsetamol yoki Ibuprofen iching\n"
        "• Ko‘p suv iching\n"
        "• Engil kiyim kiying\n"
        "• 38.5°C dan yuqori bo‘lsa — doktorga boring!",
        parse_mode="Markdown"
    )

@dp.message(lambda message: message.text == "Yo‘tal")
async def cough(message: types.Message):
    await message.answer(
        "*Yo‘tal uchun maslahat:*\n\n"
        "• Issiq choy iching (asalli)\n"
        "• Bug‘ bilan nafas oling\n"
        "• Yo‘tal siropi (doktor maslahati bilan)\n"
        "• 1 haftadan oshsa — shifokorga!",
        parse_mode="Markdown"
    )

@dp.message(lambda message: message.text == "Qorin og‘rig‘i")
async def stomach_pain(message: types.Message):
    await message.answer(
        "*Qorin og‘rig‘i uchun maslahat:*\n\n"
        "• Ovqatdan keyin 2 soat yotmang\n"
        "• Gazlangan ichimliklar ichmang\n"
        "• Smecta yoki No-shpa ichishingiz mumkin\n"
        "• Agar kuchli bo‘lsa — tez yordam chaqiring!",
        parse_mode="Markdown"
    )

# Boshqa xabarlar
@dp.message()
async def echo(message: types.Message):
    await message.answer("Iltimos, menyudan tanlang yoki /start bosing.")

# Botni ishga tushirish
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())