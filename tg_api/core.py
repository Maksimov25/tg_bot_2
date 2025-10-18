from site_api import core
import telebot
from settings import Settings
from telebot import types
from site_api.core import aaa

settings = Settings()
bot = telebot.TeleBot(settings.BOT_TOKEN.get_secret_value())


keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.row("Кошачий факт")

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        f"Привет, {message.from_user.first_name}!\n"
        f"Этот бот выдаёт случайные факты о кошках 🐱",
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda message: message.text == "Кошачий факт")
def cat_fact(message):
    fact = aaa()
    bot.send_message(message.chat.id, fact[0])

if __name__ == "__main__":
    bot.polling(none_stop=True)