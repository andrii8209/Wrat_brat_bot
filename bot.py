from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

import requests

TOKEN = "ТВОЇЙ_TELEGRAM_TOKEN"
WEATHER_API = "ТВОЇЙ_OPENWEATHER_API_KEY"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌦️ Бот погоди України\n\n"
        "Приклад:\n"
        "/weather Київ"
    )


async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "Напиши місто.\nПриклад:\n/weather Львів"
        )
        return

    city = " ".join(context.args)

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city},UA"
        f"&appid={WEATHER_API}"
        f"&units=metric"
        f"&lang=ua"
    )

    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        await update.message.reply_text(
            "❌ Місто не знайдено"
        )
        return

    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    wind = data["wind"]["speed"]

    message = (
        f"📍 Місто: {city}\n"
        f"🌡 Температура: {temp}°C\n"
        f"🤔 Відчувається як: {feels}°C\n"
        f"💧 Вологість: {humidity}%\n"
        f"💨 Вітер: {wind} м/с\n"
        f"☁️ Погода: {description}"
    )

    await update.message.reply_text(message)


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("weather", weather))

print("Бот працює...")
app.run_polling()