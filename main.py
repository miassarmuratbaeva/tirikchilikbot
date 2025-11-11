from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackContext
import json
import os
TOKEN = "8281584377:AAG2CZTNwyWWSVfTmV9ehEXOfM7WMdAMp5M"

def load_users():
    if not os.path.exists("users.json"):
        return []
    with open("users.json","r", encoding = "utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []
        
def save_user(new_user):
    users = load_users()
    for user in users:
        if user["tg_id"] == new_user["tg_id"]:
            return None
    users.append(new_user)
    with open("users.json", "w", encoding= "utf-8")as f:
        json.dump(users, f , indent=4 , ensure_ascii=False)
    return new_user
def get_keyboard():
    keyboard = [
        ["Mahsulotlar", "Savat"],
        ["Hamkorlik", "Malumot"],
        ["Tilni tanlash"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
def start(update: Update, context: CallbackContext):
    user = update.effective_user
    username = user.first_name

    new_user = {
        "tg_id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "username": user.username
    }
    save_user(new_user)
    update.message.reply_text(f"Assalamu alaykum {username}!",
                              reply_markup=get_keyboard()
                              )
def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    print(" Bot ishga tushdi")
    updater.start_polling()
    updater.idle()
main()