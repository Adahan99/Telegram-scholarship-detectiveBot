from aiogram import types, Dispatcher, F
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
from data_storage import user_profiles

# State
class DocumentStates(StatesGroup):
    waiting_for_name = State()
    waiting_for_age = State()
    waiting_for_gpa = State()
    waiting_for_ielts = State()
    waiting_for_sat = State()
    waiting_for_major = State()
# Start
async def start_fill_documents(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("Введите ваше имя:")
    await state.set_state(DocumentStates.waiting_for_name)

# NAME
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Введите ваш возраст:")
    await state.set_state(DocumentStates.waiting_for_age)

# AGE
async def process_age(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Возраст должен быть числом. Попробуйте ещё раз:")
        return
    await state.update_data(age=int(message.text))
    await message.answer("Введите ваш GPA (например, 3.5):")
    await state.set_state(DocumentStates.waiting_for_gpa)

# GPA
async def process_gpa(message: types.Message, state: FSMContext):
    try:
        gpa = float(message.text.replace(',', '.'))
        if gpa < 0 or gpa > 5:
            await message.answer("GPA должен быть от 0 до 5. Попробуйте ещё раз:")
            return
    except:
        await message.answer("Некорректный формат GPA. Попробуйте ещё раз:")
        return
    await state.update_data(gpa=gpa)
    await message.answer("Введите ваш IELTS (0-9):")
    await state.set_state(DocumentStates.waiting_for_ielts)

# IELTS
async def process_ielts(message: types.Message, state: FSMContext):
    try:
        ielts = float(message.text.replace(',', '.'))
        if ielts < 0 or ielts > 9:
            await message.answer("IELTS должен быть от 0 до 9. Попробуйте ещё раз:")
            return
    except:
        await message.answer("Некорректный формат IELTS. Попробуйте ещё раз:")
        return
    await state.update_data(ielts=ielts)
    await message.answer("Введите ваш SAT (0-1600):")
    await state.set_state(DocumentStates.waiting_for_sat)

# SAT
async def process_sat(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("SAT должен быть числом. Попробуйте ещё раз:")
        return
    sat = int(message.text)
    if sat < 0 or sat > 1600:
        await message.answer("SAT должен быть в диапазоне 0-1600. Попробуйте ещё раз:")
        return
    await state.update_data(sat=sat)
    await message.answer("Введите вашу специальность:")
    await state.set_state(DocumentStates.waiting_for_major)

# Major
async def process_major(message: types.Message, state: FSMContext):
    major = message.text.strip()
    if len(major) < 2:
        await message.answer("Пожалуйста, введите корректное название специальности.")
        return
    await state.update_data(major=major)

    data = await state.get_data()
    user_id = message.from_user.id
    user_profiles[user_id] = {
        "name": data.get("name"),
        "age": data.get("age"),
        "gpa": data.get("gpa"),
        "ielts": data.get("ielts"),
        "sat": data.get("sat"),
        "major": data.get("major")
    }

    await message.answer("✅ Все данные сохранены! Можете посмотреть их в разделе 👤 Мой профиль.")
    await state.clear()

# Регистрация хендлеров
def register_handlers(dp: Dispatcher):
    dp.message.register(start_fill_documents, F.text == "📄 Заполнить документы")
    dp.message.register(process_name, StateFilter(DocumentStates.waiting_for_name))
    dp.message.register(process_age, StateFilter(DocumentStates.waiting_for_age))
    dp.message.register(process_gpa, StateFilter(DocumentStates.waiting_for_gpa))
    dp.message.register(process_ielts, StateFilter(DocumentStates.waiting_for_ielts))
    dp.message.register(process_sat, StateFilter(DocumentStates.waiting_for_sat))
    dp.message.register(process_major, StateFilter(DocumentStates.waiting_for_major))
