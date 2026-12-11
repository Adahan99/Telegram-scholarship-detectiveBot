from aiogram import types, Dispatcher
from aiogram.fsm.context import FSMContext
from bot.states.user_states import GPACalcForm

async def start_gpa_calc(message: types.Message, state: FSMContext):
    await message.answer("Сколько у вас пятёрок? Если нет — напишите 'нет'")
    await state.set_state(GPACalcForm.fives)

async def input_fives(message: types.Message, state: FSMContext):
    text = message.text.strip().lower()
    fives = 0 if text == 'нет' else int(text)
    await state.update_data(fives=fives)
    await message.answer("Сколько у вас четвёрок? Если нет — напишите 'нет'")
    await state.set_state(GPACalcForm.fours)

async def input_fours(message: types.Message, state: FSMContext):
    text = message.text.strip().lower()
    fours = 0 if text == 'нет' else int(text)
    await state.update_data(fours=fours)
    await message.answer("Сколько у вас троек? Если нет — напишите 'нет'")
    await state.set_state(GPACalcForm.threes)

async def input_threes(message: types.Message, state: FSMContext):
    text = message.text.strip().lower()
    threes = 0 if text == 'нет' else int(text)
    await state.update_data(threes=threes)
    await message.answer("Сколько у вас двоек? Если нет — напишите 'нет'")
    await state.set_state(GPACalcForm.twos)

async def input_twos(message: types.Message, state: FSMContext):
    text = message.text.strip().lower()
    twos = 0 if text == 'нет' else int(text)
    await state.update_data(twos=twos)

    data = await state.get_data()
    total_grades = data['fives'] + data['fours'] + data['threes'] + data['twos']
    if total_grades == 0:
        await message.answer("Невозможно рассчитать GPA, так как нет оценок")
        await state.clear()
        return

    total_points = (
        data['fives'] * 5 +
        data['fours'] * 4 +
        data['threes'] * 3 +
        data['twos'] * 2
    )
    gpa = round(total_points / total_grades, 2)
    await state.update_data(gpa=gpa)

    await message.answer(f"📊 Ваш рассчитанный GPA: {gpa}")
    await state.clear()

def register_handlers(dp: Dispatcher):
    dp.message.register(start_gpa_calc, lambda m: m.text == "📊 Калькулятор GPA")
    dp.message.register(input_fives, GPACalcForm.fives)
    dp.message.register(input_fours, GPACalcForm.fours)
    dp.message.register(input_threes, GPACalcForm.threes)
    dp.message.register(input_twos, GPACalcForm.twos)
