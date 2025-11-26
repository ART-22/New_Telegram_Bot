import random
import corect_bot
import os
import time
import threading
from corect_bot import bot
from data.pro_reclam import times, text


@bot.message_handler(commands=['vipvideo'])
def st(message):
    if not corect_bot.buy_premium_subscription:
        bot.send_message(message.chat.id, '⛔ Ця функція доступна лише з преміумом. Використай /premium для активації.')
        return
    available_videos = [video for video in times.keys() if os.path.exists(video)]

    if not available_videos:
        bot.send_message(message.chat.id, "⚠️ Немає доступних відео. Перевір папку TV/")
        return
    troo = ""
    t = random.choice(text)
    random_videos = random.choice(list(times.keys())) 
    shop = times[random_videos]['produkt']
    texss="ви купили преміум функції тепер ми вам відправляєм посилання де цей товар можна купити дешевше "
    dechevo = times[random_videos]['dechevo']
    if  corect_bot.buy_premium_subscription == False:
        with open(random_videos, 'rb') as video:
            bot.send_video(message.chat.id, video=video ,caption=f"Ми тобі пропонуємо подивитися на новий асортимент годиників 🎬\n "f"{t} \n {shop} ")
    else:
        troo += f"{texss}\n{dechevo}"
        with open(random_videos, 'rb') as video:
            bot.send_video(chat_id=message.chat.id, video=video, caption=f"Ми тобі пропонуємо подивитися на новий асортимент годиників 🎬\n "f"{t} \n {shop}\n {troo} ")


def newvideo_reclam():
    global buy_premium_subscription
    while True:
        try:
            pro = False
            if not corect_bot.buy_premium_subscription:
                corect_bot.buy_premium_subscription = True
                pro = True
            class DummyMessage:
                chat = type('obj', (object,), {'id': 5066501749})
            st(DummyMessage())
            if pro:
                buy_premium_subscription = False
                corect_bot.buy_premium_subscription = False
        except Exception as e:
            print(f"[ERROR] знову проблема : {e}")
        time.sleep(614950)  


threading.Thread(target=newvideo_reclam, daemon=True).start()
