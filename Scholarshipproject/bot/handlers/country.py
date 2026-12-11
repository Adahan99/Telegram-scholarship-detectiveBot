from aiogram import types, Dispatcher, F
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
from data_storage import user_profiles

class CountryStates(StatesGroup):
    waiting_for_country = State()

async def start_choose_country(message: types.Message, state: FSMContext):
    await state.set_state(CountryStates.waiting_for_country)
    await message.answer("Пожалуйста, введите название страны:")

async def process_country(message: types.Message, state: FSMContext):
    country_name = message.text.strip()
    user_id = message.from_user.id

    profile = user_profiles.get(user_id, {})
    profile["country"] = country_name
    user_profiles[user_id] = profile

    await message.answer(f"Страна сохранена: {country_name}")
    await state.clear()

def register_handlers(dp: Dispatcher):
    dp.message.register(start_choose_country, F.text == "🌍 Выбрать страну")
    dp.message.register(process_country, StateFilter(CountryStates.waiting_for_country))
