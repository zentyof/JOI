from aiogram import Router, types, F
from aiogram.filters import Command

router = Router()

ADMIN_IDS = [123456789]  # Replace with actual admin IDs

@router.message(Command("admin"))
async def cmd_admin(message: types.Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("Доступ запрещен")
        return
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="Пользователи", callback_data="admin_users")],
        [types.InlineKeyboardButton(text="Подписки", callback_data="admin_subs")],
        [types.InlineKeyboardButton(text="Серверы", callback_data="admin_servers")],
        [types.InlineKeyboardButton(text="Статистика", callback_data="admin_stats")]
    ])
    await message.answer("Админ-панель:", reply_markup=keyboard)

@router.callback_query(lambda c: c.data == "admin_users")
async def admin_users(callback: types.CallbackQuery):
    # List users
    await callback.message.answer("Пользователи: 100 активных")

@router.callback_query(lambda c: c.data == "admin_subs")
async def admin_subs(callback: types.CallbackQuery):
    # Manage subscriptions
    await callback.message.answer("Управление подписками")

@router.callback_query(lambda c: c.data == "admin_servers")
async def admin_servers(callback: types.CallbackQuery):
    # Manage servers
    await callback.message.answer("Управление серверами")

@router.callback_query(lambda c: c.data == "admin_stats")
async def admin_stats(callback: types.CallbackQuery):
    # Show stats
    await callback.message.answer("Статистика: Доход 1000 USD, Пользователи 100")