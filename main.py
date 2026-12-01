import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from config import BOT_TOKEN, BOT_NAME

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"👑 أهلاً بك في {BOT_NAME}\n\n"
        "🚀 أرسل ملف HTML وسنساعدك في نشر موقعك.\n\n"
        "📌 الأوامر:\n"
        "/start - القائمة الرئيسية\n"
        "/help - المساعدة"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 طريقة الاستخدام:\n"
        "1- أرسل ملف HTML.\n"
        "2- انتظر معالجة الملف.\n"
        "3- احصل على رابط موقعك."
    )

async def receive_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    document = update.message.document

    if not document:
        return

    if not document.file_name.lower().endswith(".html"):
        await update.message.reply_text(
            "❌ من فضلك أرسل ملف HTML فقط."
        )
        return

    await update.message.reply_text(
        "✅ استلمت ملفك بنجاح!\n"
        "⏳ جاري تجهيز نظام النشر..."
    )

def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(filters.Document.ALL, receive_file)
    )

    print("EMPEROR HTML HOSTER IS RUNNING...")
    app.run_polling()

if __name__ == "__main__":
    main()
