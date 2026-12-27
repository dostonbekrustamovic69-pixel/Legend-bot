import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
T = {
 "uz": ["🌍 Tilni tanlang", "🔥 SALOM, LEGEND! 🔥\n\n👋 Xush kelibsan!\nLEGEND BILLIARD botiga xush kelibsan! 😎\n\n🎮 Oyinlar - omadingni sinab kor!\n🏆 Reyting - kim kuchli ekanini kor!\n💎 Sovgalar - har kuni bonus ol!\n\n👥 Guruh: @Legend_bliard\n👑 Admin: @dostonceek\n\n🍀 Omad senga!", "🎱 Oynash", "👥 Oyinchi guruhi", "🌍 Til", "👑 Admin"],
 "ru": ["🌍 Выберите язык", "🔥 ПРИВЕТ, LEGEND! 🔥\n\n👋 Добро пожаловать!\nТы в LEGEND BILLIARD! 😎\n\n🎮 Игры - испытай свою удачу!\n🏆 Рейтинг - узнай кто самый сильный!\n💎 Подарки - получай бонус каждый день!\n\n👥 Группа: @Legend_bliard\n👑 Админ: @dostonceek\n\n🍀 Удачи тебе!", "🎱 Играть", "👥 Группа игроков", "🌍 Язык", "👑 Админ"],
 "kr": ["🌍 Тилни танланг", "🔥 САЛОМ, LEGEND! 🔥\n\n👋 Хуш келибсан!\nLEGEND BILLIARD ботига хуш келибсан! 😎\n\n🎮 Ўйинлар - омадингни синаб кўр!\n🏆 Рейтинг - ким энг кучли эканини кўр!\n💎 Совғалар - ҳар куни бонус ол!\n\n👥 Гуруҳ: @Legend_bliard\n👑 Админ: @dostonceek\n\n🍀 Омад сенга!", "🎱 Ўйнаш", "👥 Ўйинчилар гуруҳи", "🌍 Тил", "👑 Админ"]
}
def lang_kb():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("🇺🇿 Ozbekcha", callback_data="lang_uz"))
    m.add(InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru"))
    m.add
