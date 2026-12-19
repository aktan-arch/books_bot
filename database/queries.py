import aiosqlite
from database.db import DB_NAME

async def add_book(title, author, year, genre):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            "INSERT INTO books (title, author, year, genre) VALUES (?, ?, ?, ?)",
            (title, author, year, genre)
        )
        await db.commit()

async def get_all_books():
    async with aiosqlite.connect(DB_NAME) as db:
        cursor = await db.execute("SELECT * FROM books")
        return await cursor.fetchall()

async def delete_book(book_id):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("DELETE FROM books WHERE id = ?", (book_id,))
        await db.commit()