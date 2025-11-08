from peewee import SqliteDatabase, MySQLDatabase
import os

# Автоматически выбираем базу данных
if os.getenv('USE_MYSQL', 'false').lower() == 'true':
    from app.config.config import Config
    db = MySQLDatabase(
        Config.MYSQL_DB,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT
    )
    print("🔗 Используется MySQL")
else:
    db = SqliteDatabase('countries.db')
    print("🔗 Используется SQLite")