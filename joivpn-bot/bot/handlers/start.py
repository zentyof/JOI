from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

router = Router()

class Onboarding(StatesGroup):
    waiting_plan = State()

@router.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="Открыть JOIvpn", web_app=types.WebAppInfo(url="https://github.com/zentyof/JOI/tree/master/joivpn-miniapp"))],
        [types.InlineKeyboardButton(text="Подписка", callback_data="subscription")]
    ])
    await message.answer("Добро пожаловать в JOIvpn! Используйте Mini App для управления VPN.", reply_markup=keyboard)

@router.message(Onboarding.waiting_plan)
async def process_plan(message: types.Message, state: FSMContext):
    plan = message.text.lower()
    if plan in ["free", "premium"]:
        # Вызов API для создания подписки
        await message.answer(f"План {plan} выбран. Перейдите к оплате.")
        await state.clear()
    else:
        await message.answer("Неверный план. Выберите Free или Premium.")