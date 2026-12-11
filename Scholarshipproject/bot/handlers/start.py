from aiogram import Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

router = Router()

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📄 Заполнить документы"),
            KeyboardButton(text="🌍 Выбрать страну"),
        ],
        [
            KeyboardButton(text="📊 Калькулятор GPA"),
            KeyboardButton(text="🎓 Подобрать вузы"),
        ],
        [
            KeyboardButton(text="👤 Мой профиль"),
        ],
    ],
    resize_keyboard=True,
    one_time_keyboard=False
)

from aiogram.filters import CommandStart

@router.message(CommandStart())
async def start_handler(message: Message):
    text = (
        "*Привет!* 👋\n"
        "_Я — Scholarship Detective Bot, твой помощник в поиске стипендий по выбранной стране._ 🌍🎓\n\n"
        "*Как пользоваться:*\n"
        "1️⃣ Нажми кнопку *📄 Заполнить документы* и введи свои данные.\n"
        "2️⃣ Выбери страну, в которой хочешь учиться.\n"
        "3️⃣ Нажми *🎓 Подобрать вуз*, и ИИ предложит лучшие варианты с стипендиями!\n\n"
        "⌛ _Учти, что поиск может занять несколько секунд, поэтому немного подожди — результат того стоит!_\n\n"
        "Выбери действие в меню ниже."
    )
    await message.answer(text, reply_markup=main_menu, parse_mode="Markdown")


def register_handlers(dp):
    dp.include_router(router)