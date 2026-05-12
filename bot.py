import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

choices = ["камень", "ножницы", "бумага"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Напиши: камень, ножницы или бумага"
    )

async def game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_choice = update.message.text.lower()

    if user_choice not in choices:
        await update.message.reply_text(
            "Напиши только: камень, ножницы или бумага"
        )
        return

    bot_choice = random.choice(choices)

    result = ""

    if user_choice == bot_choice:
        result = "Ничья!"
    elif (
        (user_choice == "камень" and bot_choice == "ножницы") or
        (user_choice == "ножницы" and bot_choice == "бумага") or
        (user_choice == "бумага" and bot_choice == "камень")
    ):
        result = "Ты победил!"
    else:
        result = "Бот победил!"

    await update.message.reply_text(
        f"Ты выбрал: {user_choice}\n"
        f"Бот выбрал: {bot_choice}\n\n"
        f"{result}"
    )

app = ApplicationBuilder().token("8772848267:AAHemlr8iMQD5VkvzeBhW9PWZOj59t_mkpk").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, game))

print("Бот запущен...")
app.run_polling()
