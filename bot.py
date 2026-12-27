import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise ValueError("TOKEN topilmadi!")

bot = telebot.TeleBot(TOKEN)

T = {
    "uz": {
        "welcome": "🔥 SALOM, LEGEND! 🔥\n\n👋 Xush kelibsan!\nLEGEND BILLIARD botiga xush kelibsan! 😎\n\n🎮 O'yinlar\n🏆 Reyting\n💎 Sovg'alar\n\n👥 Guruh: @Legend_bliard\n👑 Admin: @dostonceek",
        "play": "🎱 O'ynash",
        "group": "👥 O'yinchi guruhi",
        "lang": "🌍 Til",
        "admin": "👑 Admin"
    },
    "ru": {
        "welcome": "🔥 ПРИВЕТ, LEGEND! 🔥\n\nДобро пожаловать в LEGEND BILLIARD! 😎",
        "play": "🎱 Играть",
        "group": "👥 Группа игроков",
        "lang": "🌍 Язык",
        "admin": "👑 Админ"
    },
    "kr": {
        "welcome": "🔥 САЛОМ, LEGEND! 🔥\n\nLEGEND BILLIARD ботига хуш келибсан! 😎",
        "play": "🎱 Ўйнаш",
        "group": "👥 Ўйинчилар гуруҳи",
        "lang": "🌍 Тил",
        "admin": "👑 Админ"
    }
}

def lang_kb():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data="lang_uz"))
    kb.add(InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru"))
    kb.add(InlineKeyboardButton("🇺🇿 Ўзбекча", callback_data="lang_kr"))
    return kb

def main_kb(lang):
    t = T[lang]
    kb = InlineKeyboardMarkup()

    kb.add(InlineKeyboardButton(
        t["play"], url="https://google.com"
    ))

    kb.add(InlineKeyboardButton(
        t["group"], url="https://t.me/Legend_bliard"
    ))

    kb.add(InlineKeyboardButton(
        t["admin"], url="https://t.me/dostonceek"
    ))

    kb.add(InlineKeyboardButton(
        t["lang"], callback_data="change"
    ))

    return kb

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🌍 Tilni tanlang / Выберите язык",
        reply_markup=lang_kb()
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    if call.data.startswith("lang_"):
        lang = call.data.split("_")[1]

        bot.edit_message_text(
            T[lang]["welcome"],
            call.message.chat.id,
            call.message.message_id,
            reply_markup=main_kb(lang)
        )

    elif call.data == "change":
        bot.edit_message_text(
            "🌍 Tilni tanlang / Выберите язык",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=lang_kb()
        )

    bot.answer_callback_query(call.id)

print("LEGEND BILLIARD BOT ISHLAMOQDA!")

bot.infinity_polling()
