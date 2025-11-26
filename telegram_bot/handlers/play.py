from corect_bot import bot, user_states
import corect_bot
from data.game_dani import pley
from telebot.types import Message
import random

@bot.message_handler(commands=['play'])
def start_game(message: Message):
    if not corect_bot.buy_premium_subscription :
        bot.send_message(message.chat.id, '⛔ Ця гра доступна лише з преміумом. Використай /premium для активації.')
        return

    user_states[message.chat.id] = 'waiting_for_choice'
    bot.send_message(message.chat.id, '🎮 Давай зіграємо в 🪨 камінь, ✂ ножиці, 📃 папір! Напиши свою відповідь. Якщо хочеш завершити гру — напиши "стоп".')

@bot.message_handler(func=lambda message: True)
def handle_choice(message: Message):
    chat_id = message.chat.id
    if user_states.get(chat_id) != 'waiting_for_choice':
        return

    text = message.text.lower()
    if text in ['стоп', 'stop', 'хватить', 'досить']:
        user_states.pop(chat_id)
        bot.send_message(chat_id, 'Гру завершено. Напиши /play щоб почати знову.')
        return

    if text not in pley:
        bot.send_message(chat_id, '❗ Вибери: камінь, ножиці або папір.')
        return

    bot_choice = random.choice(pley)
    bot.send_message(chat_id, f'Я вибрав: {bot_choice}')

    if text == bot_choice:
        result = 'Нічия!'
    elif (text == 'камінь' and bot_choice == 'ножиці') or (text == 'ножиці' and bot_choice == 'папір') or (text == 'папір' and bot_choice == 'камінь'):
        result = 'Ти виграв!'
    else:
        result = 'Я виграв!'

    bot.send_message(chat_id, result)