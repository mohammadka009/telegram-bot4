# bot.py
import os
from telegram.ext import Application, CommandHandler

# دریافت توکن از Environment Variable
TOKEN = os.environ.get("TOKEN")

if not TOKEN:
    raise ValueError("توکن ربات پیدا نشد! لطفاً متغیر محیطی TOKEN را تنظیم کنید.")

# تابع پاسخ به /start
async def start(update, context):
    await update.message.reply_text("سلام! 👋 خوش اومدی به ربات من 🤖")

# تابع اصلی
def main():
    # ساخت اپلیکیشن
    app = Application.builder().token(TOKEN).build()

    # اضافه کردن Handler برای دستور /start
    app.add_handler(CommandHandler("start", start))

    print("ربات آنلاین شد ✅")

    # اجرای ربات
    app.run_polling()

if __name__ == "__main__":
    main()
