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
    pass

def main_markup(language):
    pass