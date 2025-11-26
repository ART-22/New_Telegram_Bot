
from corect_bot import bot
import corect_bot
import random
from telebot.types import Message
from data.media_dani import youtube,tiktok




@bot.message_handler(commands=['pricol'])
def core (message: Message):
    if not corect_bot.buy_premium_subscription:
        print("працює")
        bot.send_message(message.chat.id, '⛔ Ця функція доступна лише з преміумом. Використай /premium для активації.')
        return
    print("типу працює")
    random_link2 = random.choice(youtube+tiktok)
    bot.send_message(message.chat.id, f'ось тобі прикол {random_link2}')
@bot.message_handler(commands=['pricolyoutube'])
def te(message:Message):
    
    random_link = random.choice(youtube)
    bot.send_message(message.chat.id, f'ось тобі прикол {random_link}')
@bot.message_handler(commands=['pricoltiktoke'])
def terr(message:Message):
    if not corect_bot.buy_premium_subscription:
        bot.send_message(message.chat.id, '⛔ Ця функція доступна лише з преміумом. Використай /premium для активації.')
        return
    random_link4 = random.choice(tiktok)
    bot.send_message(message.chat.id, f'ось тобі прикол {random_link4}')
