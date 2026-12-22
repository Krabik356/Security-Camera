import envs
import asyncio
from telebot.async_telebot import AsyncTeleBot

env = envs.get_envs()
bot = AsyncTeleBot(env["TG_TOKEN"])


#handlers


async def main():
    await bot.polling(none_stop=True)

asyncio.run(main())