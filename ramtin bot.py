import logging
import re
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

TOKEN = "8322655904:AAG5_H60RyzvHjEykoPcj9YSOtkorQCvmyU"
ADMINS = [5670366628, 6317050457]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text(
            "سلام! 👋\n"
            "پیام ناشناس خودت رو بنویس و بفرست.\n"
            "ادمین‌ها پیام رو می‌بینن و می‌تونن جواب بدن."
        )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text or not update.message.from_user:
        return
    
    sender_id = update.message.from_user.id
    sender_name = update.message.from_user.first_name or "ناشناس"
    
    if sender_id in ADMINS:
        return
    
    text = update.message.text
    
    # ساخت منشن قابل کلیک برای ادمین
    user_mention = f'<a href="tg://user?id={sender_id}">{sender_name}</a>'
