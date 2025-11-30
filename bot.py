from aiogram import Bot, Dispatcher, types
import asyncio

BOT_TOKEN = "8443354275:AAF1l8m7Amszmjzot8MTfSXF00azTqDr8tw"

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    @dp.message()
    async def echo(message: types.Message):
        await message.answer("ربات فعال شد — پیام شما: " + message.text)

    print("Bot started...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
