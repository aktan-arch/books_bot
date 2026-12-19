from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from database.queries import add_book, get_all_books, delete_book

router = Router()

@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привет! Я бот для книг.\n\n"
        "/add Название | Автор | Год | Жанр\n"
        "/books - все книги\n"
        "/delete ID - удалить книгу"
    )

@router.message(Command("add"))
async def add(message: Message):
    text = message.text.replace("/add", "").strip()
    parts = [p.strip() for p in text.split("|")]

    if len(parts) != 4:
        await message.answer("Пиши так:\n/add Манас | Народный | 1000 | Эпос")
        return

    title, author, year, genre = parts
    await add_book(title, author, int(year), genre)
    await message.answer(f"Книга «{title}» добавлена")

@router.message(Command("books"))
async def books(message: Message):
    all_books = await get_all_books()

    if not all_books:
        await message.answer("Пока книг нет")
        return

    text = "Список книг:\n\n"
    for book in all_books:
        text += f"{book[0]}. {book[1]} - {book[2]} ({book[3]}), {book[4]}\n"

    await message.answer(text)

@router.message(Command("delete"))
async def delete(message: Message):
    book_id = message.text.replace("/delete", "").strip()

    if not book_id.isdigit():
        await message.answer("Пиши так: /delete 1")
        return

    await delete_book(int(book_id))
    await message.answer("Книга удалена")