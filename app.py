from flask import Flask
import telebot
import threading

# =====================
# НАСТРОЙКИ
# =====================
SITE_NAME = "ТАПАЛКА ДЛЯ ОЛИ"
BOT_TOKEN = "7950739492:AAENFzhHltbZ3g6fEkXZXrsP7mYsMw1-byE"
ADMIN_CHAT_ID = 6250705588  # ← ВСТАВЬ СВОЙ TELEGRAM ID

# =====================
# TELEGRAM BOT
# =====================
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        f"👋 Привет!\nЭто бот сайта «{SITE_NAME}»\n\nНапиши любое сообщение ✨"
    )

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, "✅ Сообщение получено!")

# =====================
# FLASK SITE
# =====================
app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>{SITE_NAME}</title>
        <style>
            body {{
                margin: 0;
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                background: linear-gradient(120deg, #667eea, #764ba2);
                font-family: Arial;
                color: white;
            }}
            .box {{
                background: rgba(0,0,0,0.3);
                padding: 40px;
                border-radius: 20px;
                text-align: center;
                width: 320px;
            }}
            button {{
                margin-top: 20px;
                padding: 15px 30px;
                font-size: 16px;
                border: none;
                border-radius: 10px;
                cursor: pointer;
                background: #00ffcc;
            }}
            button:hover {{
                background: #00cca3;
            }}
        </style>
    </head>
    <body>
        <div class="box">
            <h1>{SITE_NAME}</h1>
            <p>Оля потапай кнопку</p>
            <button onclick="sendMessage()">ТАП</button>
        </div>

        <script>
            function sendMessage() {{
                fetch("/send")
                .then(() => alert("Сообщение отправлено! 🚀"));
            }}
        </script>
    </body>
    </html>
    """

@app.route("/send")
def send():
    bot.send_message(
        ADMIN_CHAT_ID,
        "🔔 Сообщение с сайта!\nКто-то нажал кнопку 🚀"
    )
    return "ok"

# =====================
# ЗАПУСК
# =====================
def run_bot():
    bot.polling(none_stop=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    app.run(host="0.0.0.0", port=5000)