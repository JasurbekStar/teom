import telebot

TOKEN = "8296714145:AAER6uoD0oDgAaa77bm9W_A0ixLQHEWWUuA"  # bu yerga 2-bot tokeni
bot = telebot.TeleBot(TOKEN)

menu = {
    "Osh": 20000,
    "Lavash": 18000,
    "Burger": 25000,
    "Cola": 8000
}

orders = {}


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,
                     "🍽 MenuBot-ga xush kelibsiz!\n"
                     "/menu – menyu\n"
                     "/order – buyurtmalarim\n"
                     "/buyurtma nomi – ovqat buyurtma berish")


@bot.message_handler(commands=['menu'])
def menu_show(message):
    text = "📋 Menyu:\n\n"
    for item, price in menu.items():
        text += f"{item} – {price} so'm\n"
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=['order'])
def show_orders(message):
    if message.chat.id not in orders or len(orders[message.chat.id]) == 0:
        bot.send_message(message.chat.id, "❗ Sizda buyurtma yo‘q")
    else:
        text = "🛒 Buyurtmalaringiz:\n" + "\n".join(orders[message.chat.id])
        bot.send_message(message.chat.id, text)


@bot.message_handler(func=lambda m: True)
def handle_order(message):
    item = message.text.strip()

    if item in menu:
        orders.setdefault(message.chat.id, []).append(item)
        bot.send_message(message.chat.id, f"✔ Buyurtma qabul qilindi: {item}")
    else:
        bot.send_message(message.chat.id, "❗ Menyuda bunday mahsulot yo‘q")


bot.polling(none_stop=True)
