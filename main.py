import telebot
from telebot import apihelper
import shutil
import os

# --- تنظیم سرور لوکال ---
apihelper.API_URL = "http://localhost:8081/bot{0}/{1}"

# اگه سرورت رو با پورت یا هاست دیگه‌ای بالا آوردی، همینجا عوضش کن
bot = telebot.TeleBot("")

# افزایش timeout درخواست‌های HTTP کتابخونه (برای getFile فایل‌های بزرگ)
apihelper.READ_TIMEOUT = 600
apihelper.CONNECT_TIMEOUT = 600
CONTAINER_DATA_PATH = "/var/lib/telegram-bot-api"
HOST_DATA_PATH = "/var/lib/docker/volumes/telegram-bot-api-data/_data"
STORAGE_DIR = "/root/savedfile/"
os.makedirs(STORAGE_DIR, exist_ok=True)


@bot.message_handler(content_types=['document'])
def handle_docs(message):
    try:
        bot.reply_to(message, "در حال دریافت فایل، صبر کن...")

        file_id = message.document.file_id
        file_info = bot.get_file(file_id)  # فراخوانی getFile روی سرور لوکال

        # چون سرور با --local بالا اومده، file_info.file_path
        # مسیر مستقیم روی دیسک خود سرور تلگرام‌بات‌ای‌پی‌آی هست
        src_path = file_info.file_path.replace(CONTAINER_DATA_PATH, HOST_DATA_PATH)
        dest_path = os.path.join(STORAGE_DIR, message.document.file_name)

        shutil.move(src_path, dest_path)

        bot.reply_to(message, f"فایل ذخیره شد ✅\n{dest_path}")

    except Exception as e:
        bot.reply_to(message, f"خطا: {e}")


bot.infinity_polling(timeout=60, long_polling_timeout=60)


bot.infinity_polling()