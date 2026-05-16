import os

TOKEN = "8724339200:AAGngGv1tBHlx6PlVzNPkGo9MdqVFMNcwB8"
ADMIN_CHAT = 7306086746

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ADMINS_FILE = os.path.join(BASE_DIR, "admins.txt")
DB_PATH = os.path.join(BASE_DIR, "database", "database.db")

# Создаем папку для базы если её нет
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)