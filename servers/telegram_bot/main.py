import database
import envs
import asyncio
import sys
import selectors
from telebot.async_telebot import AsyncTeleBot

env = envs.get_envs()
print(env)
bot = AsyncTeleBot(env["TG_TOKEN"])
pool = database.get_pool(2, 10, env["DB_NAME"], env["DB_USER"], env["DB_PASSWORD"])


@bot.message_handler(commands=["start"])
async def start(message):
    user_id = message.from_user.id
    user_name = message.from_user.username

    async with pool.connection() as conn:
        result = await database.find_user(conn, user_id)
        if not result:
            #SEND MESSAGE ABOUT CHOICE
            await bot.send_message(message.from_user.id, "")
            return

        state = await database.get_users_state(user_id)
        if state == "work":
            #SEND MESSAGE ABOUT SUCCESSFUL RETURNING
            return

        await database.change_users_state(user_id, "choice")
        #SEND MESSAGE ABOUT CHOICE




async def main():
    await pool.open()
    await bot.polling(non_stop=True)
    await pool.close()

if sys.platform == "win32":
        def selector_loop_factory():
            return asyncio.SelectorEventLoop(selectors.SelectSelector())

        asyncio.run(main(), loop_factory=selector_loop_factory)
asyncio.run(main())