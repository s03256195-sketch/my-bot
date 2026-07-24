import asyncio
import re
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

# Твой API токен
TOKEN = "8617736327:AAEJ4C5bWpITSHZsrdI1ODSADXHzgDZksak"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(F.text)
async def handle_rhyme(message: Message):
    # Приводим текст к нижнему регистру для удобной проверки
    text = message.text.lower()

    # Ищем изолированные слова "да" и "нет"
    if re.search(r"\bда\b", text):
        await message.reply("Пизда")
    elif re.search(r"\bнет\b", text):
        await message.reply("Пидора ответ")


async def main():
    print("Бот успешно запущен и готов к работе!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())