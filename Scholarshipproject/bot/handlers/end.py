from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from bot.handlers.start import router as start_router

router = Router()

@router.message(F.text == "/end")
async def end_session(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Сеанс завершён. Возвращаю в главное меню ⬇️")
    await start_router.handlers[0].callback(message)

def register_handlers(dp):
    dp.include_router(router)
