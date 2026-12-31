import logging

from telegram import ForceReply, Update,ReplyKeyboardMarkup,KeyboardButton
from telegram.ext import Application,ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters


TOKEN = "9006349541:AAHwUwu69L8496EwJhgCocL-Joe5q-v5svQ"

main_menu_keyboard=[
    [KeyboardButton("Menu"),
     KeyboardButton("cart")],
    [KeyboardButton("Contact"),
         KeyboardButton("hours")],
]

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    reply_markup=ReplyKeyboardMarkup(
        main_menu_keyboard,
        resize_keyboard=True,
        one_time_keyboard=False
    )
    await update.message.reply_text('Welcome to tutorial bot! choose one option:',reply_markup=reply_markup)
    
async def echo(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text(update.message.text)

async def help(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text('How can I help you?')

async def handle_menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text("Our menu:\n\n1.C# 2.Python 3.Java script ")
   
async def handle_menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text("Our menu:\n\n1.C# 2.Python 3.Java script ")
   
async def handle_contact(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text("start chat with uor team support: @lilili")
      
async def handle_cart(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text("Enter your cart")
   
async def handle_hours(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text("24/7")   

      
      
def main():
    app=ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('start',start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND),echo))
    app.add_handler(MessageHandler(filters.Regex('^Menu$'),handle_menu))
    app.add_handler(MessageHandler(filters.Regex('^contact$'),handle_contact))
    app.add_handler(MessageHandler(filters.Regex('^cart$'),handle_cart))
    app.add_handler(MessageHandler(filters.Regex('^hours$'),handle_hours))
    
    
    
    app.add_handler(CommandHandler('help',help))
    app.add_handler()
    
    app.run_polling()
    
    

if __name__=="__main__":
    main()
            