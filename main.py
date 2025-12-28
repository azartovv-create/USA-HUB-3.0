import telebot
from telebot import types
from flask import Flask
import threading

# Твой токен
TOKEN = "8341434584:AAGG_J_z-Arh0PTE5vIEFRpz_eadg4uxCdI"
bot = telebot.TeleBot(TOKEN)

# Публичные каналы
CHANNELS = ["@USANEWRAP", "@USAGANGG"]
# Приватный канал
ACCESS_LINK = "https://t.me/+UBna5Mr2-HQxY2Ri"

# --- Flask для Render ---
app = Flask("")

@app.route("/")
def home():
    return "Bot is running!"

def run():
    app.run(host="0.0.0.0", port=10000)

threading.Thread(target=run).start()
# -------------------

# --- Telegram Bot ---
@bot.message_handler(commands=["start"])
def start(message):
    chat_id = message.chat.id
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text="Далее", callback_data="check_subs"))
    bot.send_message(
        chat_id,
        "Привет! 👋\nЧтобы получить доступ, подпишись на наши каналы и нажми 'Далее'.",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data == "check_subs")
def check_subs(call):
    chat_id = call.message.chat.id
    not_subscribed = []

    # Проверяем подписку на каждый канал
    for channel in CHANNELS:
        try:
            member = bot.get_chat_member(channel, chat_id)
            if member.status not in ["member", "creator", "administrator"]:
                not_subscribed.append(channel)
        except Exception:
            not_subscribed.append(channel)

    if not_subscribed:
        text = "Вы не подписаны на следующие каналы:\n"
        for c in not_subscribed:
            text += f"{c}\n"
        text += "\nПожалуйста, подпишитесь и нажмите 'Далее' снова."
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(text="Далее", callback_data="check_subs"))
        bot.send_message(chat_id, text, reply_markup=markup)
    else:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(text="Перейти в приват", url=ACCESS_LINK))
        bot.send_message(
            chat_id,
            "Отлично! В привате будут выходить ежедневные сливы твоих любимых артистов.\n"
            "Включите уведомления в наших каналах, чтобы ничего не пропустить!",
            reply_markup=markup
        )

bot.infinity_polling()