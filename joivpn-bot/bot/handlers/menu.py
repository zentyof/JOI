from aiogram import Router, types, F
from aiogram.filters import Command

router = Router()

@router.message(Command("menu"))
async def cmd_menu(message: types.Message):
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="Подписка", callback_data="subscription")],
        [types.InlineKeyboardButton(text="Серверы", callback_data="servers")],
        [types.InlineKeyboardButton(text="Устройства", callback_data="devices")],
        [types.InlineKeyboardButton(text="Приложение", callback_data="app")]
    ])
    await message.answer("Главное меню JOIvpn:", reply_markup=keyboard)

@router.callback_query(lambda c: c.data == "subscription")
async def callback_subscription(callback: types.CallbackQuery):
    # Get subscription status from API
    await callback.message.answer("Ваша подписка: Premium до 2025-01-01")

@router.callback_query(lambda c: c.data == "servers")
async def callback_servers(callback: types.CallbackQuery):
    # List servers
    await callback.message.answer("Серверы: US, EU, AS")

@router.callback_query(lambda c: c.data == "devices")
async def callback_devices(callback: types.CallbackQuery):
    # List devices
    await callback.message.answer("Устройства: iPhone, Android")

@router.callback_query(lambda c: c.data == "app")
async def callback_app(callback: types.CallbackQuery):
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="Открыть iOS", url="joivpn://")],
        [types.InlineKeyboardButton(text="Открыть Android", url="joivpn://")]
    ])
    await callback.message.answer("Открыть приложение:", reply_markup=keyboard)