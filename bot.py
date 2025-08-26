import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Токен берём из переменной окружения BOT_TOKEN (Render так безопаснее)
TOKEN = os.getenv("BOT_TOKEN")

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет 👋 Я бот, запущенный на Render!")

# Команда /help
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Я пока что умею только отвечать на /start и /help 😉")

def main():
    # Создаём приложение
    app = Application.builder().token(TOKEN).build()

    # Регистрируем команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    # Запускаем бота
    app.run_polling()

if __name__ == "__main__":
    main()
