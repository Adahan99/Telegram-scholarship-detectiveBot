from aiogram import types, Dispatcher
from data_storage import user_profiles

async def show_profile(message: types.Message):
    user_id = message.from_user.id
    profile = user_profiles.get(user_id, {})

    text = (
        f"👤 Ваш профиль:\n"
        f"Имя: {profile.get('name', 'не заполнено')}\n"
        f"Возраст: {profile.get('age', 'не заполнено')}\n"
        f"GPA: {profile.get('gpa', 'не заполнено')}\n"
        f"IELTS: {profile.get('ielts', 'не заполнено')}\n"
        f"SAT: {profile.get('sat', 'не заполнено')}\n"
        f"Страна: {profile.get('country', 'не выбрана')}\n"
        f"Специальность: {profile.get('major', 'не выбрана')}"
    )

    await message.answer(text)

def register_handlers(dp: Dispatcher):
    dp.message.register(show_profile, lambda msg: msg.text == "👤 Мой профиль")
