import database
import envs
import asyncio
import sys
import selectors
from messages import messages, languages
import markups
import http_client
from telebot.async_telebot import AsyncTeleBot

env = envs.get_envs()
print(env)
bot = AsyncTeleBot(env["TG_TOKEN"])
pool = database.get_pool(2, 10, env["DB_NAME"], env["DB_USER"], env["DB_PASSWORD"])
client = http_client.getClient(env["OPENROUTER_TOKEN"])


@bot.message_handler(commands=["start"])
async def start(message):
    user_id = message.from_user.id
    user_name = message.from_user.username

    async with pool.connection() as conn:
        result = await database.find_user(conn, user_id)

        if not result:
            await database.add_user(conn, user_id, user_name)
            await bot.send_message(user_id, messages["en"]["start"], parse_mode="Markdown")
            await bot.send_message(user_id, messages["en"]["language"], parse_mode="Markdown")
            await bot.send_message(user_id, messages["en"]["language_markup"], reply_markup=markups.language_markup("en"), parse_mode="Markdown")
            return

        state = await database.get_users_state(conn, user_id)
        language = await database.get_users_language(conn, user_id)
        if state == "work":
            await bot.send_message(user_id, messages[language]["returning"], parse_mode="Markdown")
            await bot.send_message(user_id, messages[language]["main_markup"], reply_markup=markups.main_markup(language), parse_mode="Markdown")
            return

        await database.change_users_state(conn, user_id, "choice")
        await bot.send_message(user_id, messages[language]["choice"], parse_mode="Markdown")
        await bot.send_message(user_id, messages[language]["choice_markup"], reply_markup=markups.choice_markup(language), parse_mode="Markdown")

@bot.message_handler(commands=["menu"])
async def menu(message):
    user_id = message.from_user.id
    async with pool.connection() as conn:
        language = await database.get_users_language(conn, user_id)

        await bot.send_message(user_id, messages[language]["main_markup"], reply_markup=markups.main_markup(language), parse_mode="Markdown")
        await database.change_users_state(conn, user_id, "work")

@bot.callback_query_handler()
async def calls(call):
    await bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    data = call.data

    async with pool.connection() as conn:
        if data in languages.keys():
            await database.change_users_language(conn, user_id, languages[data])
            language = await database.get_users_language(conn, user_id)
            await bot.send_message(call.from_user.id, messages[language]["language_success"], parse_mode="Markdown")

            await database.change_users_state(conn, user_id, "choice")
            await bot.send_message(user_id, messages[language]["choice"], parse_mode="Markdown")
            await bot.send_message(user_id, messages[language]["choice_markup"], reply_markup=markups.choice_markup(language), parse_mode="Markdown")

        elif data == "Add":
            language = await database.get_users_language(conn, user_id)

            await database.change_users_state(conn, user_id, "add_id")
            await bot.send_message(user_id, messages[language]["add_id"], parse_mode="Markdown")

        elif data == "Join":
            language = await database.get_users_language(conn, user_id)

            await database.change_users_state(conn, user_id, "join_id")
            await bot.send_message(user_id, messages[language]["join_id"], parse_mode="Markdown")

        elif data == "Manipulations":
            language = await database.get_users_language(conn, user_id)

            await bot.send_message(user_id, messages[language]["manipulations"], parse_mode="Markdown", reply_markup=(await markups.manipulations_markup(conn, user_id, language)))

        elif "Camera" in data:
            camera_id = data.split(":")[1]
            language = await database.get_users_language(conn, user_id)
            cameras_data = await database.get_cameras_data(conn, camera_id)

            await database.change_users_state(conn, user_id, f'camera:{camera_id}')
            await bot.send_message(user_id, messages[language]["settings"](camera_id, cameras_data["name"], cameras_data["password"], cameras_data["is_working"], user_id), parse_mode="Markdown", reply_markup=(await markups.cameras_settings(conn, camera_id, language)))

        elif data == "Start":
            state = await database.get_users_state(conn, user_id)
            language = await database.get_users_language(conn, user_id)
            if "camera" not in state:
                await bot.send_message(user_id, messages[language]["camera_not_in_state"], parse_mode="Markdown")
                return

            camera_id = state.split(":")[1]
            await database.set_cameras_working_state(conn, camera_id, True)

            await bot.send_message(user_id, messages[language]["cameras_start"], parse_mode="Markdown")

            cameras_data = await database.get_cameras_data(conn, camera_id)
            await bot.send_message(user_id, messages[language]["settings"](camera_id, cameras_data["name"], cameras_data["password"], cameras_data["is_working"], user_id), parse_mode="Markdown", reply_markup=(await markups.cameras_settings(conn, camera_id, language)))

        elif data == "Stop":
            state = await database.get_users_state(conn, user_id)
            language = await database.get_users_language(conn, user_id)
            if "camera" not in state:
                await bot.send_message(user_id, messages[language]["camera_not_in_state"], parse_mode="Markdown")
                return

            camera_id = state.split(":")[1]
            await database.set_cameras_working_state(conn, camera_id, False)

            await bot.send_message(user_id, messages[language]["cameras_stop"], parse_mode="Markdown")

            cameras_data = await database.get_cameras_data(conn, camera_id)
            await bot.send_message(user_id, messages[language]["settings"](camera_id, cameras_data["name"], cameras_data["password"], cameras_data["is_working"], user_id), parse_mode="Markdown", reply_markup=(await markups.cameras_settings(conn, camera_id, language)))

        elif data == "Change_name":
            state = await database.get_users_state(conn, user_id)
            language = await database.get_users_language(conn, user_id)
            if "camera" not in state:
                await bot.send_message(user_id, messages[language]["camera_not_in_state"], parse_mode="Markdown")
                return

            camera_id = state.split(":")[1]
            await database.change_users_state(conn, user_id, f'change_cameras_name:{camera_id}')
            await bot.send_message(user_id, messages[language]["change_cameras_name"], parse_mode="Markdown")

        elif data == "Change_password":
            state = await database.get_users_state(conn, user_id)
            language = await database.get_users_language(conn, user_id)
            if "camera" not in state:
                await bot.send_message(user_id, messages[language]["camera_not_in_state"], parse_mode="Markdown")
                return

            camera_id = state.split(":")[1]
            await database.change_users_state(conn, user_id, f'change_cameras_password:{camera_id}')
            await bot.send_message(user_id, messages[language]["change_cameras_password"], parse_mode="Markdown")

        elif data == "Menu":
            language = await database.get_users_language(conn, user_id)
            await database.change_users_state(conn, user_id, "work")
            await bot.send_message(user_id, messages[language]["main_markup"], reply_markup=markups.main_markup(language), parse_mode="Markdown")

        elif data == "Videos":
            pass

        elif data == "Delete":
            state = await database.get_users_state(conn, user_id)
            language = await database.get_users_language(conn, user_id)
            if "camera" not in state:
                await bot.send_message(user_id, messages[language]["camera_not_in_state"], parse_mode="Markdown")
                return

            camera_id = state.split(":")[1]
            await database.delete_camera(conn, camera_id)
            await bot.send_message(user_id, messages[language]["successful_delete"], parse_mode="Markdown")
            await database.change_users_state(conn, user_id, "work")
            await bot.send_message(user_id, messages[language]["main_markup"], reply_markup=markups.main_markup(language), parse_mode="Markdown")


@bot.message_handler()
async def msgs(message):
    user_id = message.from_user.id
    user_name = message.from_user.username

    async with pool.connection() as conn:
        result = await database.find_user(conn, user_id)
        if not result:
            await database.add_user(conn, user_id, user_name)
            await bot.send_message(user_id, messages["en"]["start"], parse_mode="Markdown")
            await bot.send_message(user_id, messages["en"]["language"], parse_mode="Markdown")
            await bot.send_message(user_id, messages["en"]["language_markup"], reply_markup=markups.language_markup("en"), parse_mode="Markdown")
            return

        language = await database.get_users_language(conn, user_id)
        state = await database.get_users_state(conn, user_id)

        if state == "language":
            await bot.send_message(user_id, messages[language]["language_message"], parse_mode="Markdown")
            return
        elif state == "choice":
            await bot.send_message(user_id, messages[language]["choice_message"], parse_mode="Markdown")
            return
        elif state == "add_id":
            cameras_id = message.text
            print(cameras_id)
            if not cameras_id.isdigit():
                await bot.send_message(user_id, messages[language]["invalid_id"], parse_mode="Markdown")
                return

            is_ok = await database.find_free_camera(conn, cameras_id)
            if not is_ok:
                await bot.send_message(user_id, messages[language]["add_find_error"], parse_mode="Markdown")
                return

            await database.change_users_state(conn, user_id, f'add_password:{cameras_id}')
            await bot.send_message(user_id, messages[language]["add_password"], parse_mode="Markdown")

        elif "add_password" in state:
            cameras_id = state.split(":")[1]
            password = message.text
            if len(password) > 50:
                await bot.send_message(user_id, messages[language]["invalid_password"], parse_mode="Markdown")
                return

            await database.register_camera(conn, cameras_id, user_id, password)
            await bot.send_message(user_id, messages[language]["add_success"], parse_mode="Markdown")
            await bot.send_message(user_id, messages[language]["main_markup"], reply_markup=markups.main_markup(language), parse_mode="Markdown")
            await database.change_users_state(conn, user_id, "work")

        elif state == "join_id":
            cameras_id = message.text
            print(cameras_id)
            if not cameras_id.isdigit():
                await bot.send_message(user_id, messages[language]["invalid_id"], parse_mode="Markdown")
                return

            is_ok = await database.find_camera(conn, cameras_id)
            if not is_ok:
                await bot.send_message(user_id, messages[language]["join_find_error"], parse_mode="Markdown")
                return

            await database.change_users_state(conn, user_id, f'join_password:{cameras_id}')
            await bot.send_message(user_id, messages[language]["join_password"], parse_mode="Markdown")

        elif "join_password" in state:
            cameras_id = state.split(":")[1]
            password = message.text
            if len(password) > 50:
                await bot.send_message(user_id, messages[language]["invalid_password"], parse_mode="Markdown")
                return

            is_ok = await database.join_camera(conn, cameras_id, password, user_id)
            if not is_ok:
                await bot.send_message(user_id, messages[language]["join_fail"], parse_mode="Markdown")
                return

            await bot.send_message(user_id, messages[language]["join_success"], parse_mode="Markdown")
            await bot.send_message(user_id, messages[language]["main_markup"], reply_markup=markups.main_markup(language), parse_mode="Markdown")
            await database.change_users_state(conn, user_id, "work")

        elif state == "work":
            text = message.text
            joke = await http_client.getJoke(client, env["JOKE_MODEL"], language, text)
            if joke != False:
                await bot.send_message(user_id, joke, parse_mode="Markdown")

        elif "change_cameras_name" in state:
            language = await database.get_users_language(conn, user_id)
            camera_id = state.split(":")[1]
            name = message.text

            if len(name) > 50:
                await bot.send_message(user_id, messages[language]["invalid_cameras_param"], parse_mode="Markdown")
                return

            await database.change_cameras_name(conn, camera_id, name)
            await bot.send_message(user_id, messages[language]["change_cameras_name_success"], parse_mode="Markdown")
            await database.change_users_state(conn, user_id, f'camera:{camera_id}')
            cameras_data = await database.get_cameras_data(conn, camera_id)
            await bot.send_message(user_id, messages[language]["settings"](camera_id, cameras_data["name"], cameras_data["password"], cameras_data["is_working"], user_id), parse_mode="Markdown", reply_markup=(await markups.cameras_settings(conn, camera_id, language)))

        elif "change_cameras_password" in state:
            language = await database.get_users_language(conn, user_id)
            camera_id = state.split(":")[1]
            password = message.text

            if len(password) > 50:
                await bot.send_message(user_id, messages[language]["invalid_cameras_param"], parse_mode="Markdown")
                return

            await database.change_cameras_password(conn, camera_id, password)
            await bot.send_message(user_id, messages[language]["change_cameras_password_success"], parse_mode="Markdown")
            await database.change_users_state(conn, user_id, f'camera:{camera_id}')
            cameras_data = await database.get_cameras_data(conn, camera_id)
            await bot.send_message(user_id, messages[language]["settings"](camera_id, cameras_data["name"], cameras_data["password"], cameras_data["is_working"], user_id), parse_mode="Markdown", reply_markup=(await markups.cameras_settings(conn, camera_id, language)))

        else:
            pass


async def main():
    await pool.open()
    await bot.polling(non_stop=True)
    await pool.close()

if sys.platform == "win32":
        def selector_loop_factory():
            return asyncio.SelectorEventLoop(selectors.SelectSelector())

        asyncio.run(main(), loop_factory=selector_loop_factory)
else:
    asyncio.run(main())