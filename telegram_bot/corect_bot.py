
import telebot
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
cammands_start = (
    "/start - Запустити бота і ознайомитись з його можливостями"
    "\nце є рекламний бот (годиників ) який вам надсилає найкращі фото та відео годинників з свого асортименту  "
    "\n/premium - Отримати інформацію про преміум підписку та її можливості"
    "\n/play - Грати в гру камінь, ножиці, папір (преміум функція)"
    "\n/pricol - Отримати випадковий прикол з YouTube або TikTok (преміум функція)"
    "\n/pricolyoutube - Отримати випадковий прикол з YouTube (без преміум функція)"
    "\n/pricoltiktoke - Отримати випадковий прикол з TikTok (преміум функція)"
    "\n /vipvideo - отримати відео огляд годинників (преміум функція лише для перегляду команди у списку її немає бути )"
    "\n /product - отримати розгляд годиників які  в наявності (за преміум надаються прямі посилання на товар ) "
)
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, f"Вітаю! Я ваш бот.\n{cammands_start}")

buy_premium_subscription = False
user_states = {}

print(" Поточна директорія запуску", os.getcwd())
