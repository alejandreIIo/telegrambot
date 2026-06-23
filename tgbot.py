from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
TOKEN = "gg"
CHANELL_URL =  "https://t.me/slezhuzasoboy"   # Ссылка на каналpip
#async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    #await update.message.reply_text("Привет! Как насчет укреплять здоровье вместе?")
# Словарь: хэштег → ссылка на сообщение в канале
hashtags = {
    "#вес": f"{CHANELL_URL}/5",
    "#спорт": f"{CHANELL_URL}/10",
    "#питание": f"{CHANELL_URL}/15",
    "#зрение": f"{CHANELL_URL}/20",
}

# Приветствие
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["Делаем 💪"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)

    await update.message.reply_text(
        "Привет! Как насчёт укреплять здоровье вместе?",
        reply_markup=reply_markup
    )

# Ответ "Делаем"
async def do_it(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["#вес", "#спорт"], ["#питание", "#зрение"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)

    await update.message.reply_text(
        "Тематики пишутся в ТГК — *Слежу за собой* 🧘\nВыбери, о чём хочешь почитать:",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

# Пользователь выбирает хэштег
async def handle_hashtag(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()
    if text in hashtags:
        keyboard = [["Темы 📚"]]
        reply_markup = ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
        await update.message.reply_text(
            f"Переходи по ссылке и читай пост с этим тегом): {hashtags[text]}",
            reply_markup=reply_markup
        )


    else:
        await update.message.reply_text("Не нашёл такой темы 😕")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("Делаем"), do_it))
    app.add_handler(MessageHandler(filters.Regex("^Темы 📚$"), do_it))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_hashtag))

    print("Бот запущен 🚀")
    app.run_polling()

if __name__ == "__main__":
    main()