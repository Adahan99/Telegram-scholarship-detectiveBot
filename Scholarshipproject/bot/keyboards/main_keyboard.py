from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📄 Заполнить документы"), KeyboardButton(text="🌍 Выбрать страну")],
        [KeyboardButton(text="📊 Калькулятор GPA"), KeyboardButton(text="🎓 Подобрать вуз")],
        [KeyboardButton(text="👤 Мой профиль")]
    ],
    resize_keyboard=True
)