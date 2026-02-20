import os
import telebot
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
API = os.getenv("API")

print(TOKEN)


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def handle_start(message):
    bot.reply_to(
        message,
        "Hello! I'm a bot to test K8S",
    )   

@bot.message_handler(commands=["check"])
def handle_get(message):
    API_return = "".join((API,"return"))
    request = requests.get(API_return).json()
    print(request)
    bot.reply_to(
    message,
    request,
)  

if __name__ == "__main__":
    print("Telegram bot is running...")
    bot.infinity_polling()
    print("Telegram bot is stopped.")