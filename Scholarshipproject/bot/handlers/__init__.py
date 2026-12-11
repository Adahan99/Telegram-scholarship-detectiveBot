from aiogram import Dispatcher
from . import documents, country, gpa_calc, profile, recommend, start, end


def register_all_handlers(dp: Dispatcher):
    documents.register_handlers(dp)
    country.register_handlers(dp)
    gpa_calc.register_handlers(dp)
    profile.register_handlers(dp)
    recommend.register_handlers(dp)
    end.register_handlers(dp)
    start.register_handlers(dp)
