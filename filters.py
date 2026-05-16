from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery
from config import DB_PATH
import sqlite3

def is_user_admin(user_id: int) -> bool:
    """Проверка является ли пользователь админом (из БД)"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT 1 FROM admins WHERE user_id = ?", (user_id,))
        result = cur.fetchone() is not None
        conn.close()
        return result
    except:
        return False

class IsAdmin(BaseFilter):
    async def __call__(self, obj: Message | CallbackQuery) -> bool:
        user_id = obj.from_user.id
        return is_user_admin(user_id)

class IsNotBanned(BaseFilter):
    async def __call__(self, obj: Message | CallbackQuery) -> bool:
        user_id = obj.from_user.id
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        
        # Проверяем существование пользователя
        cur.execute("SELECT status FROM users WHERE user_id = ?", (user_id,))
        row = cur.fetchone()
        
        # Если пользователя нет - создаем запись
        if row is None:
            cur.execute("INSERT INTO users (user_id, status) VALUES (?, ?)", (user_id, "Активный✅"))
            conn.commit()
            conn.close()
            return True
        
        status = row[0]
        conn.close()
        return status == "Активный✅"