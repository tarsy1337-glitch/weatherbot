import os

from dotenv import load_dotenv
from telebot import TeleBot, types
from apscheduler.schedulers.background import BackgroundScheduler

from utils import (
    coord_by_city, 
    weather_by_coords,
    get_first_arg
)
from db import Db

load_dotenv()

bot = TeleBot(os.environ.get("TG_TOKEN"))
scheduler = BackgroundScheduler()

@bot.message_handler(commands=["weather"])
def get_weather(message):
    city_name = get_first_arg(message.text)
    if not city_name:
        bot.send_message(message.chat.id, "Город не введен")
        return

    coords = coord_by_city(city_name)
    if not coords:
        bot.send_message(
            message.chat.id,
            "Город не распознан. Попробуйте корректное название"
        )
        return

    weather = weather_by_coords(*coords)
    if not weather:
        bot.send_message(
            message.chat.id,
            "Погода не найдена"
        )
        return

    bot.send_message(
        message.chat.id,
        f"Температура в городе {city_name} составляет {weather['temp']}{weather['temp_unit']}"
    )

@bot.message_handler(commands=["remind_weather"])
def remind_weather(message):
    city_name = get_first_arg(message.text)
    if not city_name:
        bot.send_message(message.chat.id, "Город не введен")
        return

    coords = coord_by_city(city_name)
    if not coords:
        bot.send_message(
            message.chat.id,
            "Город не распознан. Попробуйте корректное название"
        )
        return

    db = Db()
    db.create_remind(
        message.from_user.id,
        city_name,
        *coords,
    )
    bot.send_message(
        message.chat.id,
        "Напоминание установлено"
    )

def run_reminds(bot):
    db = Db()
    reminds = db.get_reminds()
    for remind in reminds:
        weather = weather_by_coords(
            remind["latitude"], 
            remind["longitude"],
        )
        if weather:
            bot.send_message(
                remind["user_id"],
                f"Температура в городе {remind['city_name']} составляет {weather['temp']}{weather['temp_unit']}"
            )

scheduler.add_job(
    run_reminds,
    "interval",
    hours=10,
    args=[bot]
)

scheduler.start()
try:
    bot.infinity_polling()
finally:
    print("Шедулер остановлен")
    scheduler.shutdown()
