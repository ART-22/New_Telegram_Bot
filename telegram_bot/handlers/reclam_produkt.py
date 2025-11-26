import time
import corect_bot
import random
import threading
from corect_bot import bot
from data.reclama import reclama ,recla



@bot.message_handler(commands=['product'])
def ste(message):
    random_key = random.choice(list(reclama.keys()))
    selected = reclama[random_key]
    sho = selected['prod']
    dec = selected['deche']
    fot = selected['fo']
    rand = random.choice(recla)

    if  corect_bot.buy_premium_subscription == False:

        for file_name in fot:
            file_p = f"RE/{file_name}"
            with open(file_p, 'rb') as photo:
                bot.send_photo(message.chat.id,photo=photo,caption=f"Ми вам підібрали найкращі фото годиників  \n{rand } \n"f"{sho} \n  ")
    else:
        for file_name in fot:
            file_p = f"RE/{file_name}"
            with open(file_p, 'rb') as photo:
                bot.send_photo(message.chat.id,photo=photo,caption=f"Ми вам підібрали найкращі фото годиників  \n{rand } \n "f"{sho} \n {dec} ")


def newrecklam():
    while True:
        try:
            class DummyMessage:
                chat = type('obj', (object,), {'id': 5066501749})
            ste(DummyMessage())  
        except Exception as e:
            print(f"[ERROR] prroblema фото: {e}")
        time.sleep(29200)


threading.Thread(target=newrecklam, daemon=True).start()