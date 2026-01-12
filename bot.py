import telebot

TOKEN = "8417351724:AAFjHcdtRRB_0em_v0yZSdOVfkJ_oeTxEKA"
ADMIN_ID = 8034496090  # твой Telegram ID

bot = telebot.TeleBot(TOKEN)

# связь: сообщение админу → пользователь
message_map = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "✉️ Напиши свой вопрос, и администратор ответит тебе."
    )

@bot.message_handler(func=lambda m: True)
def handle_messages(message):

    # ====== АДМИН ОТВЕЧАЕТ ======
    if message.from_user.id == ADMIN_ID and message.reply_to_message:
        replied_id = message.reply_to_message.message_id

        if replied_id in message_map:
            user_id = message_map[replied_id]

            bot.send_message(
                user_id,
                f"📩 Ответ администратора:\n\n{message.text}"
            )
            bot.send_message(ADMIN_ID, "✅ Ответ отправлен пользователю")
        else:
            bot.send_message(ADMIN_ID, "❌ Не удалось найти пользователя")

        return

    # ====== ПОЛЬЗОВАТЕЛЬ ПИШЕТ ВОПРОС ======
    if message.from_user.id != ADMIN_ID:
        sent = bot.send_message(
            ADMIN_ID,
            f"❓ Вопрос от @{message.from_user.username or message.from_user.id}:\n\n{message.text}"
        )

        message_map[sent.message_id] = message.from_user.id

        bot.send_message(
            message.chat.id,
            "✅ Вопрос отправлен администратору. Жди ответ 🙂"
        )

# запуск
bot.infinity_polling()
