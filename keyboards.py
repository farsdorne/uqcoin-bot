from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=" Магазин", callback_data="shop")],
        [InlineKeyboardButton(text=" История операций", callback_data="history")],
        [InlineKeyboardButton(text="🔄 Обновить", callback_data="refresh")]
    ])

def admin_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💰 Пополнить", callback_data="admin_add_balance")],
        [InlineKeyboardButton(text="📦 Создать товар", callback_data="admin_create_item")],
        [InlineKeyboardButton(text="📊 Статистика", callback_data="admin_stats")]
    ])

def shop_menu(items):
    buttons = []
    for item in items:
        buttons.append([InlineKeyboardButton(text=f"{item[1]} ({item[2]} uq)", callback_data=f"buy_{item[0]}")])
    buttons.append([InlineKeyboardButton(text=" Назад", callback_data="back_to_menu")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)
