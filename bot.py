import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram import Dispatcher
from parse import get_flights

API_TOKEN = '8289394330:AAEXXHj2_MVe1VvRgynv8v6nCJQRDK8RvAE'
CHAT_ID = '-1002682050691'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


async def send_flights():
    cache = set()
    while True:
        flights = get_flights()
        updates = []
        for flight in flights:
            if flight not in cache:
                updates.append(flight)
        if updates:
            chunk_size = 50
            for i in range(0, len(updates), chunk_size):
                msg = '\n'.join(updates[i:i+chunk_size])
                await bot.send_message(CHAT_ID, msg)
            cache.update(updates)
        await asyncio.sleep(60)


@dp.message()
async def start_cmd(message: types.Message):
    if message.text == '/start':
        await message.reply('Бот запущен!')



async def main():
    asyncio.create_task(send_flights())
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
