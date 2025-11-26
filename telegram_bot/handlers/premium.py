from telebot import types
from corect_bot import bot
import corect_bot


@bot.message_handler(commands=['premium'])
def set(message):
    but = types.InlineKeyboardMarkup()
    Button=(types.InlineKeyboardButton(text='Купити преміум 🛒', callback_data='buy_premium'))
    Button1=(types.InlineKeyboardButton(text='Купив преміум 🛒', callback_data='yes_premium'))
    Button2=(types.InlineKeyboardButton(text='надані можливость ', callback_data='new_premium'))
    but.add(Button)
    but.add(Button1)
    but.add(Button2)
    bot.send_message(message.chat.id, 'Виберіть кнопку для оплати преміум підписки та отримайте преміум \n до оплати 70 грн - місяць \n до оплати 700 грн - рік', reply_markup=but)
    
@bot.callback_query_handler(func=lambda call: True)
def on_click(call):
    
    if  call.data == 'buy_premium':
        bot.send_message(call.message.chat.id, 'закиньте гроші на цей номер телефону 0686731439 коли закинете гроші виберіть кнопку [ купив преміум ] для перевірки та надання послуг ')
    elif call.data == 'yes_premium':
        if not corect_bot.buy_premium_subscription:
            corect_bot.buy_premium_subscription = True
            print("зміна була змінена усе працює")
        bot.send_message(call.message.chat.id, '🎉 Преміум активовано!')
        return 
    else:
        bot.send_message(call.message.chat.id, 'Вам відкриваються нові можливості преміум підписки 🎉 \n  тепер вам надаються прями посилання на товар щоб ви могли швидше і зручніше замовити свій товар\n вам тепер доступні нові команди \n /play - це гра в камін ножниці та папір \n /pricoltiktoke - це команда яка дає вам посилання на тік ток приколи \n /pricolyoutube - це команда яка дає вам посилання на ютуб приколи \n /pricol - це команда яка дає вам посилання на тік ток та ютуб приколи ')
        
    