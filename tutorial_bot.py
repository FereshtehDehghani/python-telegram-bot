import logging

from telegram import ForceReply, Update
from telegram.ext import Application,ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters


TOKEN = "9006349541:AAHwUwu69L8496EwJhgCocL-Joe5q-v5svQ"


async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Hello! I am tutorial bot, Do you want learning')
    
async def echo(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text(update.message.text)

async def help(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text('How can I help you?')

def main():
    app=ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('start',start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND),echo))
    app.add_handler(CommandHandler('help',help))
    
    app.run_polling()
    
    

if __name__=="__main__":
    main()
            