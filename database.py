import aiosqlite
import os

DB_PATH = "/data/uqcoin.db" if os.path.exists("/data") else "uqcoin.db"

async def init_db():
    # Создаем папку /data, если её нет (на случай локального теста)
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True) if "/" in DB_PATH else None
    
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                balance INTEGER DEFAULT 0,
                last_coin_date TEXT
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                price INTEGER
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS purchases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                item_name TEXT,
                purchase_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()

async def get_user(user_id):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)) as cursor:
            row = await cursor.fetchone()
            if not row:
                await db.execute("INSERT INTO users (user_id) VALUES (?)", (user_id,))
                await db.commit()
                return {"user_id": user_id, "balance": 0}
            return {"user_id": row[0], "username": row[1], "balance": row[2], "last_coin_date": row[3]}

async def add_balance(user_id, amount):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("UPDATE users SET balance = balance + ? WHERE user_id = ?", (amount, user_id))
        await db.commit()

async def get_items():
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT * FROM items") as cursor:
            return await cursor.fetchall()

async def add_item(name, price):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("INSERT INTO items (name, price) VALUES (?, ?)", (name, price))
        await db.commit()

async def buy_item(user_id, item_id, price):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT name FROM items WHERE id = ?", (item_id,)) as cursor:
            item = await cursor.fetchone()
        if not item:
            return False
        await db.execute("UPDATE users SET balance = balance - ? WHERE user_id = ?", (price, user_id))
        await db.execute("INSERT INTO purchases (user_id, item_name) VALUES (?, ?)", (user_id, item[0]))
        await db.commit()
        return item[0]

async def get_purchases(user_id):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT item_name FROM purchases WHERE user_id = ?", (user_id,)) as cursor:
            rows = await cursor.fetchall()
            return [row[0] for row in rows]
