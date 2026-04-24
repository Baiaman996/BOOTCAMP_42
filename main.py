import telebot
bot = telebot.TeleBot('8534627844:AAEeJ6SCXDNHe6BumjughC3e89QzAb-ZMuk')
@bot.message_handler(commands=['start'])
def look(message):
    bot.send_message(message.chat.id,'карызды бер')

bot.polling(none_stop=True)
