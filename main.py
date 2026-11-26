import telebot
from telebot import types

bot = telebot.TeleBot("9226186374:AAG3bzNsonta6J1CHyd9hhQPNXjZMjyNxds")

# Змінні
step = 0
score = 0


@bot.message_handler(commands=['start'])
def start(message):
    global step, score
    step = 1
    score = 0

    # Створюємо кнопки для 1-го питання
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("116, 280", "232, 792, 560", "122, 522, 400", "465, 585, 120")

    bot.send_message(message.chat.id, "1. Яке найменше додатне ціле число ділиться без остачі на всі числа від 1 до 20?", reply_markup=markup)


@bot.message_handler(content_types=['text'])
def game(message):
    global step, score

    # Питання 1
    if step == 1:
        if message.text == "232, 792, 560":
            score = score + 1
            bot.send_message(message.chat.id, "Правильно!")
        else:
            bot.send_message(message.chat.id, "Неправильно! Це 232, 792, 560.")

        step = 2
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("Юпітер", "Сатурн", "Уран", "Нептун")
        bot.send_message(message.chat.id, "2. Яка планета Сонячної системи має найбільшу кількість супутників?", reply_markup=markup)

    # Питання 2
    elif step == 2:
        if message.text == "Сатурн":
            score = score + 1
            bot.send_message(message.chat.id, "Правильно!")
        else:
            bot.send_message(message.chat.id, "Неправильно! Це Сатурн.")

        step = 3
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("56", "64", "72", "81")
        bot.send_message(message.chat.id, "3. Яке число має бути наступним у послідовності? 1, 4, 9, 16, 25, 36, 49, ?", reply_markup=markup)

    # Питання 3
    elif step == 3:
        if message.text == "64":
            score = score + 1
            bot.send_message(message.chat.id, "Правильно!")
        else:
            bot.send_message(message.chat.id, "Неправильно! Буде 64.")

        step = 0
        markup = types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, f"Гру закінчено! Твій рахунок: {score} з 3.\nНатисни /start для нової гри.",
                         reply_markup=markup)


bot.polling(none_stop=True)