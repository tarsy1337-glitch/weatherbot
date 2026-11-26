import os

from dotenv import load_dotenv
from telebot import TeleBot, types

from utils import coord_by_city, weather_by_coords

load_dotenv()

bot = TeleBot(os.environ.get("TG_TOKEN"))

@bot.message_handler(commands=["weather"])
def get_weather(message):
    parts = message.text.split(" ", maxsplit=1)
    if len(parts) < 2:
        bot.send_message(message.chat.id, "Город не введен")
        return
    city_name = parts[1]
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

bot.infinity_polling()