import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
GAME_URL = "https://google.com"

@bot.message_handler(commands=['start'])
def start(message):
    name = message.from_user.first_name
    text = f"""Salom, {name} 🎱!

Bu — «LEGEND BILLIARD» (Rus bilyardi): botga qarshi yoki onlayn do'stingiz bilan o'ynang.
Pastdagi «🎱 O'ynash» tugmasini bosing — o'yin Telegram ichida to'liq ekranda ochiladi, telefonni yotiq holatga buring.

👥 Bilyard o'yinchilari guruhi:
@legend_billiard_club — u yerda o'yinchilar ko'p, sherik topib onlayn o'ynang."""
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🎱 O'ynash", web_app=WebAppInfo(url=GAME_URL)))
    markup.add(InlineKeyboardButton("👥 O'yinchilar guruhi", url="https://t.me/legend_billiard_club"))
    markup.add(InlineKeyboardButton("🌐 Til / Язык", callback_data="lang"))
    bot.send_message(message.chat.id, text, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "lang")
def lang(call):
    bot.answer_callback_query(call.id, "Hozircha faqat O'zbek tili bor 😊")

print("Bot ishga tushdi...")
bot.infinity_polling()
