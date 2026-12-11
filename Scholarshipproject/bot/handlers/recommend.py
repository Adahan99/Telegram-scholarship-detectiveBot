from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

from bot.keyboards.main_keyboard import main_keyboard
from data_storage import get_user_profile
import logging
from openai import AsyncClient
from typing import Dict, Any

router = Router()
logger = logging.getLogger(__name__)

API_KEY = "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"

# Добавляем FSM состояние для продолжения диалога
class UniversityDialog(StatesGroup):
    waiting_for_question = State()

# Клавиатура с кнопкой выхода в меню
back_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="🔙 Вернуться в меню")]],
    resize_keyboard=True,
    one_time_keyboard=True
)

async def get_university_suggestions(profile: Dict[str, Any], extra_prompt: str = "") -> str:
    prompt = (
        f"Страна: {profile.get('country', 'не указана')}\n"
        f"IELTS: {profile.get('ielts', 'не указан')}\n"
        f"SAT: {profile.get('sat', 'не указан')}\n"
        f"GPA: {profile.get('gpa', 'не указан')}\n\n"
        "Сгенерируй 3 университета с стипендиями в формате:\n"
        "1. [Университет] - [Рейтинг]\n"
        "   • [Стипендия]: (Требования: [...], Сумма: [...])\n"
        "2. [Университет] - [Рейтинг]\n"
        "   • ...\n"
        "Только реальные существующие варианты!\n"
    )
    if extra_prompt:
        prompt += f"\nДополнительный вопрос: {extra_prompt}\n"

    try:
        client = AsyncClient(
            base_url="https://openrouter.ai/api/v1",
            api_key=API_KEY,
        )
        completion = await client.chat.completions.create(
            model="qwen/qwen3-coder:free",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1500
        )
        return completion.choices[0].message.content
    except Exception as e:
        logger.error(f"API Error: {str(e)}")
        return "⚠️ Не удалось получить данные. Попробуйте позже."

@router.message(F.text == "🎓 Подобрать вузы")
async def suggest_universities(message: Message, state: FSMContext):
    user_id = message.from_user.id
    profile = get_user_profile(user_id)

    if not profile:
        await message.answer("❌ Сначала заполните профиль в разделе '📄 Заполнить документы'")
        return
    if not profile.get("country"):
        await message.answer("❌ Сначала выберите страну в разделе '🌍 Выбрать страну'")
        return

    status_msg = await message.answer("🔍 Ищем вузы... (это займет 10-20 сек)")

    try:
        result = await get_university_suggestions(profile)
        await status_msg.edit_text(f"🎓 Результаты для {profile['country']}:\n\n{result}")
        # Переходим в состояние ожидания вопроса
        await state.set_state(UniversityDialog.waiting_for_question)
        await message.answer("Если хотите уточнить или задать вопрос, напишите его ниже.\nИли нажмите кнопку, чтобы выйти в меню.\n⚠️ Внимание: ожидание ответа может занять до нескольких десятков секунд. Пожалуйста, дождитесь результата❤️.", reply_markup=back_kb)
    except Exception as e:
        logger.error(f"Ошибка: {str(e)}")
        await status_msg.edit_text("😔 Сервис временно недоступен. Попробуйте позже")

# Хендлер для продолжения диалога с ИИ или выхода в меню
@router.message(UniversityDialog.waiting_for_question)
async def university_continue_dialog(message: Message, state: FSMContext):
    if message.text == "🔙 Вернуться в меню":
        await state.clear()
        await message.answer("Вы вернулись в главное меню.", reply_markup=main_keyboard)
        return

    user_id = message.from_user.id
    profile = get_user_profile(user_id)
    question = message.text

    answer = await get_university_suggestions(profile, extra_prompt=question)
    await message.answer(answer, reply_markup=back_kb)

def register_handlers(dp):
    dp.include_router(router)
