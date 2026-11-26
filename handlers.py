"""Логіка повідомлень без Telegram: її легко тестувати."""


def start_text(first_name):
    name = (first_name or "друже").strip() or "друже"
    return (
        f"Привіт, {name}! Я твій Python Quest Bot.\n"
        "Натисни кнопку або введи /help, щоб побачити команди."
    )


def help_text():
    return (
        "Мої команди:\n"
        "/start - почати розмову\n"
        "/help - список команд\n"
        "/roll - кинути кубик (1-6)\n"
        "/about - про бота"
    )


def about_text():
    return "Мене написали на Python під час уроку про Telegram-ботів."


def roll_text(number):
    if not isinstance(number, int) or not 1 <= number <= 6:
        raise ValueError("Кубик має показати ціле число від 1 до 6")
    return f"Кубик показав: {number}!"


def unknown_text():
    return "Я ще не знаю такої команди. Натисни 'Допомога' або введи /help."