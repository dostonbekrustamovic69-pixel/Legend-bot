import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
GAME_URL = "https://google.com"

user_lang = {}

TEXTS = {
    "uz": {
        "choose": "🌍 Tilni tanlang / Выберите язык / Тилни танланг",
        "start": "🔥 SALOM, LEGEND! 🔥\n\n👋 Xush kelibsan, {name}!\nSen hozir eng zo'r botdasan 😎\n\n🎮 Bu yerda nimalar bor?\n🎲 O'yinlar - omadingni sinab ko'r!\n🏆 Reyting - kim eng kuchli ekanini ko'r!\n💎 Sovg'alar - har kuni bonus ol!\n\n👥 Guruhimizga ham qo'shil:\n👉 @Legend_bliard\n\n👑 Savol bo'lsa admin ga yoz:\n👉 @dostonceek\n\n⚡ Tayyormisan?\n👇 Pastdagi tugmani bos va o'yinni boshlaymiz!\n\n🍀 Omad senga, Legend!",
        "play": "🎱 O'ynash",
        "group": "👥 O'yinchilar guruhi",
        "lang": "🌍 Til",
        "admin": "👑 Admin"
    },
    "ru": {
        "choose": "🌍 Выберите язык / Tilni tanlang / Тилни танланг",
        "start": "🔥 ПРИВЕТ, LEGEND! 🔥\n\n👋 Добро пожаловать, {name}!\nТы в самом крутом боте 😎\n\n🎮 Что здесь есть?\n🎲 Игры - испытай свою удачу!\n🏆 Рейтинг - узнай кто самый сильный!\n💎 Подарки - получай бонус каждый день!\n\n👥 Присоединяйся к нашей группе:\n👉 @Legend_bliard\n\n👑 Если есть вопросы, пиши админу:\n👉 @dostonceek\n\n⚡ Ты готов?\n👇 Нажми кнопку ниже и начнем игру!\n\n🍀 Удачи тебе, Legend!",
        "play": "🎱 Играть",
        "group": "👥 Группа игроков",
        "lang": "🌍 Язык",
        "admin": "👑 Админ"
    },
    "kr": {
        "choose": "🌍 Тилни танланг / Tilni tanlang / Выберите язык",
        "start": "🔥
