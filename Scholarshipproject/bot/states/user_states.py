from aiogram.fsm.state import State, StatesGroup

class DocumentStates(StatesGroup):
    waiting_for_name = State()
    waiting_for_age = State()
    waiting_for_gpa = State()
    waiting_for_ielts = State()
    waiting_for_sat = State()
    waiting_for_major = State()

class GPACalcForm(StatesGroup):
    fives = State()
    fours = State()
    threes = State()
    twos = State()

class CountryStates(StatesGroup):
    waiting_for_country = State()
