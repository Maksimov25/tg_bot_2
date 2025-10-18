import types
import telebot
import webbrowser
from telebot import types

bot = telebot.TeleBot('?')

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup()
    bt1 = types.KeyboardButton('перейти на сайт')
    bt2 = types.KeyboardButton('удалить фото')
    bt3 = types.KeyboardButton('изменить текст',)
    markup.row(bt1)
    markup.row(bt2, bt3)
    #bot.send_message(message.chat.id, 'Привет', reply_markup=markup)
    file = open('photo.webp', 'rb')
    bot.send_photo(message.chat.id, file, reply_markup=markup)
    bot.register_next_step_handler(message, on_click)

def on_click(message):
    if message.text == 'перейти на сайт':
        bot.send_message(message.chat.id, 'website is open')
    elif message.text == 'удалить фото':
        bot.send_message(message.chat.id, 'del')


@bot.message_handler(content_types=['photo', 'sticker'])
def get_photo(message):
    markup = types.InlineKeyboardMarkup()
    bt1 = types.InlineKeyboardButton('перейти на сайт',
                                          url='https://torrentify.org/')
    bt2 = types.InlineKeyboardButton('удалить фото',
                                          callback_data='delete')
    bt3 = types.InlineKeyboardButton('изменить текст',
                                          callback_data='edit')
    markup.row(bt1)
    markup.row(bt2, bt3)

    bot.reply_to(message, 'Какое красивое фото!', reply_markup=markup)

@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
    if callback.data == 'delete':
        bot.delete_message(callback.message.chat.id,
                           callback.message.message_id - 1)
    elif callback.data == 'edit':
        bot.edit_message_text('Edit text',
                              callback.message.chat.id,
                              callback.message.message_id)


@bot.message_handler(commands=['site', 'website'])
def site(message):
    webbrowser.open('https://torrentify.org/')

@bot.message_handler(commands=['start'])
def main(message):
    bot.send_message(message.chat.id,
                     f'Привет, {message.from_user.first_name} '
                     f'{message.from_user.last_name}!\n')

@bot.message_handler(commands=['help'])
def main(message):
    bot.send_message(message.chat.id,
                     '<b>Help</b> <em><u>information</u></em>',
                     parse_mode='html')

@bot.message_handler()
def info(message):
    if message.text.lower() == 'привет':
        bot.send_message(message.chat.id,
                         f'Привет, {message.from_user.first_name} ' 
                         f'{message.from_user.last_name}!\n')
    elif message.text.lower() == 'id':
        bot.reply_to(message, f'ID: {message.from_user.id}\n')

#bot.infinity_polling()