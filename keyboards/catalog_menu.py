from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def catalog_kb(categories):
    keyboard = [[]]
    i = 0
    for category in categories:
        if i % 2 == 0:
            keyboard.append([])
        keyboard[i // 2].append(InlineKeyboardButton(text=category.text, callback_data=f"no:{category.id}"))
        i += 1
    keyboard.append([InlineKeyboardButton(text="Назад", callback_data="before")])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)