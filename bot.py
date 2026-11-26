"""Основний бот: приймає повідомлення і викликає логіку з handlers.py."""

import random

import telebot
from telebot import types

import handlers
from config import require_token

bot = telebot.TeleBot(require_token())


def main_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add("Кинути кубик", "Допомога")
    keyboard.add("Про бота")
    return keyboard


@bot.message_handler(commands=["start"])
def on_start(message):
    name = message.from_user.first_name if message.from_user else None
    bot.send_message(
        message.chat.id,
        handlers.start_text(name),
        reply_markup=main_keyboard(),
    )


@bot.message_handler(commands=["help"])
def on_help(message):
    bot.send_message(message.chat.id, handlers.help_text())


@bot.message_handler(commands=["about"])
def on_about(message):
    bot.send_message(message.chat.id, handlers.about_text())


@bot.message_handler(commands=["roll"])
def on_roll(message):
    number = random.randint(1, 6)
    bot.send_message(message.chat.id, handlers.roll_text(number))


# Цей обробник останній: він приймає текст, який не взяли команди вище.
@bot.message_handler(content_types=["text"])
def on_text(message):
    text = (message.text or "").strip()
    if text == "Кинути кубик":
        on_roll(message)
    elif text == "Допомога":
        on_help(message)
    elif text == "Про бота":
        on_about(message)
    else:
        bot.send_message(message.chat.id, handlers.unknown_text())


if __name__ == "__main__":
    print("Python Quest Bot працює. Зупинити: Ctrl+C")
    bot.infinity_polling(skip_pending=True)