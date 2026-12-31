from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# TOKEN = "9006349541:AAFCnZUJTc1fxUPr23F1E4dkLT79D_IeiJA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Enter the text you want to show to the user whenever they start the bot"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Your Message")

async def gmail_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("gmail link here")

async def youtube_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("youtube link")

async def linkedin_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Your linkedin profile url")

async def geeks_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("GeeksforGeeks url here")

async def unknown_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Sorry I can't recognize you, you said '{update.message.text}'"
    )

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Sorry '{update.message.text}' is not a valid command"
    )

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()

    # Command Handlers
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('youtube', youtube_url))
    app.add_handler(CommandHandler('help', help_command))
    app.add_handler(CommandHandler('linkedin', linkedin_url))
    app.add_handler(CommandHandler('gmail', gmail_url))
    app.add_handler(CommandHandler('geeks', geeks_url))

    # Message Handlers (Order matters!)
    app.add_handler(MessageHandler(filters.COMMAND, unknown))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown_text))

    print("Bot is running...")
    app.run_polling()
