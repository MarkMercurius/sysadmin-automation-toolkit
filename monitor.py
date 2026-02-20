import time
import os
import psutil
import requests
import logging
from dotenv import load_dotenv

# 1. Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s'
)
logger = logging.getLogger(__name__)

# 2. Загрузка настроек
load_dotenv()

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')
CPU_LIMIT = int(os.getenv('CPU_THRESHOLD', 85))
RAM_LIMIT = int(os.getenv('RAM_THRESHOLD', 90))
DISK_LIMIT = int(os.getenv('DISK_THRESHOLD', 90))

# Функция отправки сообщения
def send_telegram_alert(message):
    if not BOT_TOKEN or not CHAT_ID:
        logger.warning("Telegram token or Chat ID not set. Skipping alert.")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": f"⚠️ SERVER ALERT:\n{message}"}
    
    try:
        response = requests.post(url, data=data, timeout=5)
        if response.status_code == 200:
            logger.info("Alert sent to Telegram.")
        else:
            logger.error(f"Failed to send alert: {response.text}")
    except Exception as e:
        logger.error(f"Error sending telegram request: {e}")

def check_resources():
    # Проверка CPU
    cpu_usage = psutil.cpu_percent(interval=1)
    if cpu_usage > CPU_LIMIT:
        msg = f"High CPU Usage: {cpu_usage}% (Limit: {CPU_LIMIT}%)"
        logger.warning(msg)
        send_telegram_alert(msg)

    # Проверка RAM
    ram = psutil.virtual_memory()
    if ram.percent > RAM_LIMIT:
        msg = f"High RAM Usage: {ram.percent}% (Limit: {RAM_LIMIT}%)"
        logger.warning(msg)
        send_telegram_alert(msg)

    # Проверка Диска
    disk = psutil.disk_usage('/')
    if disk.percent > DISK_LIMIT:
        msg = f"Low Disk Space: {disk.percent}% used (Limit: {DISK_LIMIT}%)"
        logger.warning(msg)
        send_telegram_alert(msg)

if __name__ == "__main__":
    logger.info("Starting System Monitor...")
    logger.info(f"Limits -> CPU: {CPU_LIMIT}%, RAM: {RAM_LIMIT}%, DISK: {DISK_LIMIT}%")
    
    try:
        while True:
            check_resources()
            time.sleep(60)
    except KeyboardInterrupt:
        logger.info("Monitor stopped by user.")
