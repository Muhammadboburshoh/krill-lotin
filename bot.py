import telebot
from transliterate import to_cyrillic, to_latin
from data import TOKEN

bot = telebot.TeleBot(TOKEN, parse_mode=None) 

#masage_handler bu yerda masul, commands ichidagi buyruqlar kelsa pasdagi funksiya bajariladi
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Botimizga xush kelipsiz!\nMatin yuboring: ")

@bot.message_handler(func=lambda message: True)
def change_message(message):
    msg = message.text
    new_massage = lambda msg: to_cyrillic(msg) if msg.isascii() else to_latin(msg)

    bot.reply_to(message, new_massage(msg))

bot.infinity_polling()
