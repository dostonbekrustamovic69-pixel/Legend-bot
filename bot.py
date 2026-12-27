import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
T = {
 "uz": ["Tilni tanlang", "Salom! LEGEND BILLIARD ga xush kelibsan!\n\nGuruh: @Legend_bliard\nAdmin: @dostonceek", "Oynash", "Oyinchi guruhi", "Til", "Admin"],
 "ru": ["Vyberite yazik", "Privet! Dobro pojalovat v LEGEND BILLIARD!\n\nGruppa: @Legend_bliard\nAdmin: @dostonceek", "Igrat", "Gruppa igrokov", "Yazik", "Admin"],
 "kr": ["Tilni tanlang", "Salom! LEGEND BILLIARD ga xush kelibsan!\n\nGuruh: @Legend_bliard\nAdmin: @dostonceek", "Oynash", "Oyinchi guruhi", "Til", "Admin"]
}
def lang_kb():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("Ozbekcha", callback_data="lang_uz"))
    m.add(InlineKeyboardButton("Russkiy", callback_data="lang_ru"))
    m.add(InlineKeyboardButton("Uzbekcha", callback_data="lang_kr"))
    return m
def main_kb(l):
    t = T[l]
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton(t[2], url="https://google.com"))
    m.add(InlineKeyboardButton(t[3], url="https://t.me/Legend_bliard"))
    m.add(InlineKeyboardButton(t[5], url="https://t.me/dostonceek"))
    m.add(InlineKeyboardButton(t[4], callback_data="change"))
    return m
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Tilni tanlang / Vyberite yazik", reply_markup=lang_kb())
@bot.callback_query_handler(func=lambda c: True)
def cb(call):
    if call.data.startswith("lang_"):
        l = call.data.split("_")[1]
        n = call.from_user.first_name
        bot.send_message(call.message.chat.id, T[l][1], reply_markup=main_kb(l))
    elif call.data == "change":
        bot.send_message(call.message.chat.id, "Tilni tanlang / Vyberite yazik", reply_markup=lang_kb())
bot.infinity_polling()
