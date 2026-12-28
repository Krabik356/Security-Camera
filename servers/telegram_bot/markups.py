from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from messages import markups

def language_markup(language):
    markup = InlineKeyboardMarkup()
    buttons = []
    for lang, text in markups[language]["languages"].items():
        button = InlineKeyboardButton(text=text, callback_data=lang)
        if len(buttons) != 3:
            buttons.append(button)
            continue
        markup.add(*buttons)
        buttons = []
        buttons.append(button)
    if len(buttons) != 0:
        markup.add(*buttons)
    return markup

def choice_markup(language):
    markup = InlineKeyboardMarkup()
    button_add = InlineKeyboardButton(text=markups[language]["choice"]["Add"], callback_data="Add")
    button_join = InlineKeyboardButton(text=markups[language]["choice"]["Join"], callback_data="Join")
    markup.row(button_add)
    markup.row(button_join)

    return markup

def main_markup(language):
    markup = InlineKeyboardMarkup()
    button_add = InlineKeyboardButton(text=markups[language]["main"]["Add"], callback_data="Add")
    button_join = InlineKeyboardButton(text=markups[language]["main"]["Join"], callback_data="Join")
    button_videos = InlineKeyboardButton(text=markups[language]["main"]["Videos"], callback_data="Videos")
    button_manipulations = InlineKeyboardButton(text=markups[language]["main"]["Manipulations"], callback_data="Manipulations")
    button_support = InlineKeyboardButton(text=markups[language]["main"]["Support"], callback_data="Support")
    markup.row(button_add)
    markup.row(button_join)
    markup.row(button_videos)
    markup.row(button_manipulations)
    markup.row(button_support)

    return markup

async def manipulations_markup(conn, user_id, language):
    markup = InlineKeyboardMarkup()

    async with conn.cursor() as cur:
        await cur.execute("SELECT camera_id, cameras.name FROM relationships JOIN cameras ON cameras.id=camera_id WHERE user_id=%s", (user_id,))
        cameras = await cur.fetchall()
        print(cameras)

        buttons = []
        for camera in cameras:
            button = InlineKeyboardButton(text=f'{camera[1]} 📷', callback_data=f'Camera:{camera[0]}')
            buttons.append(button)

            if len(buttons) == 2:
                markup.add(*buttons)
                buttons.clear()
        if len(buttons) != 0:
            markup.add(*buttons)

        menu = InlineKeyboardButton(text=f'{markups[language]["manipulations"]["menu"]} 🔙', callback_data="Menu")
        markup.add(menu)

        return markup

async def cameras_settings(conn, camera_id, language):
    markup = InlineKeyboardMarkup()

    async with conn.cursor() as cur:
        await cur.execute("SELECT * FROM cameras WHERE id=%s", (camera_id,))

        start = InlineKeyboardButton(text=f'{markups[language]["settings"]["start"]} 🟢', callback_data="Start")
        stop = InlineKeyboardButton(text=f'{markups[language]["settings"]["stop"]} 🟠', callback_data="Stop")
        change_name = InlineKeyboardButton(text=f'{markups[language]["settings"]["change_name"]} ✏️', callback_data="Change_name")
        change_password = InlineKeyboardButton(text=f'{markups[language]["settings"]["change_password"]} 📝', callback_data="Change_password")
        videos = InlineKeyboardButton(text=f'{markups[language]["settings"]["videos"]} 📺', callback_data="Videos")
        delete = InlineKeyboardButton(text=f'{markups[language]["settings"]["delete"]} 🗑️', callback_data="Delete")
        menu = InlineKeyboardButton(text=f'{markups[language]["settings"]["menu"]} 🔙', callback_data="Menu")

        markup.add(start, stop)
        markup.add(change_name, change_password)
        markup.add(videos)
        markup.add(delete)
        markup.add(menu)

        return markup










