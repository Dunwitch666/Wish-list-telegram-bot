#libraries import
import os
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    ContextTypes, filters,
)
from contextlib import closing
import logging

#db import
from db import register_user

#handlers import
from handlers.ShowMyList_handler import show_my_list
from handlers.CreateNewGift_handler import create_gift_conv
from handlers.DeleteMyGift_handler import delete_gift_conv
from handlers.CloseMyList_handler import close_my_list_conv
from handlers.ShowFriendList_handler import show_friend_list_conv

#load the token
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

#logging config
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

#handle the /start command and send a welcome message with a keyboard
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    register_user(update)

    keyboard = [
        ["Мой вишлист", "Создать подарок", "Удалить подарок"],
        ["Закрыть вишлист", "Вишлист друзей"],
    ]
    markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(f"Привет {user.first_name}! Чем займемся сегодня?", reply_markup=markup)

#handle the text messages from the user and respond accordingly
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text
    if text == "Мой вишлист":
        await show_my_list(update, context)

#handle uncaught exceptions in handlers and notify the user
async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logging.exception("Exception while handling an update:", exc_info=context.error)

    if isinstance(update, Update) and update.effective_message:
        try:
            await update.effective_message.reply_text(
                "Что-то пошло не так. Попробуйте позже."
            )
        except Exception:
            logging.exception("Failed to send error message to the user.")

#main function to run the bot
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    #handlers
    app.add_handler(create_gift_conv)
    app.add_handler(delete_gift_conv)
    app.add_handler(close_my_list_conv)
    app.add_handler(show_friend_list_conv)

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_error_handler(error_handler)

    app.run_polling()

    logging.error
    logging.info

if __name__ == "__main__":
    main()
