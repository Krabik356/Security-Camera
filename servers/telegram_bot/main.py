import database
import envs
import asyncio
import sys
import selectors
from messages import messages, languages
import markups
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
            await database.add_user(conn, user_id, user_name)
            await bot.send_message(message.from_user.id, messages["en"]["start"], parse_mode="Markdown")
            await bot.send_message(message.from_user.id, messages["en"]["language"], parse_mode="Markdown")
            await bot.send_message(message.from_user.id, messages["en"]["language_markup"], reply_markup=markups.language_markup("en"), parse_mode="Markdown")
            return

        state = await database.get_users_state(conn, user_id)
        language = await database.get_users_language(conn, user_id)
        if state == "work":
            await bot.send_message(message.from_user.id, messages[language]["returning"], parse_mode="Markdown")
            await bot.send_message(message.from_user.id, messages[language]["main_markup"], reply_markup=markups.main_markup(language), parse_mode="Markdown")
            return

        await database.change_users_state(conn, user_id, "choice")
        await bot.send_message(message.from_user.id, messages[language]["choice"], parse_mode="Markdown")
        await bot.send_message(message.from_user.id, messages[language]["choice_markup"], reply_markup=markups.choice_markup(language), parse_mode="Markdown")

@bot.callback_query_handler()
async def calls(call):
    await bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    data = call.data

    async with pool.connection() as conn:
        if data in languages.keys():
            await database.change_users_language(conn, user_id, languages[data])
            await database.change_users_state(conn, user_id, "choice")
            language = await database.get_users_language(conn, user_id)
            await bot.send_message(call.from_user.id, messages[language]["language_success"], parse_mode="Markdown")
            #MOVE TO CHOICE


async def main():
    await pool.open()
    await bot.polling(non_stop=True)
    await pool.close()

if sys.platform == "win32":
        def selector_loop_factory():
            return asyncio.SelectorEventLoop(selectors.SelectSelector())

        asyncio.run(main(), loop_factory=selector_loop_factory)
asyncio.run(main())