from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton, CallbackQuery
)
from aiogram.utils import keyboard

router = Router()

def get_main_reply_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="/about")],
            [KeyboardButton(text="/start"), KeyboardButton(text="/help") ]
        ],
        resize_keyboard=True
    )

    return keyboard


def get_main_inline_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Открыть сайт", url="https://itproger.com")],
            [InlineKeyboardButton(text="Подробнее", callback_data="info_more")]
        ]
    )

    return keyboard


@router.callback_query(lambda c: c.data == "info_more")
async def process_more_info(callback: CallbackQuery):
    await callback.message.answer("Вот более подробная информация")
    await callback.answer()



@router.message(Command("start"))
@router.message(F.text.lower() == "старт")
async def start(message: Message):
    await message.answer("""*Добро пожаловать в Brude Seller Bot* ✨

_Давно хотел приобрести качественные Venmo аккаунты с балансом? Тебе определенно к нам!_ ⭐️

Ниже располагается меню, ознакамливайся 🎲\n\nНапиши /help для помощи""",
    parse_mode="Markdown")



@router.message(Command("help"))
async def help(message: Message):
    help_text = (
        "Команды:\n"
        "<b>/start</b> - запустить бот\n"
        "<i>/help</i> - <a href='https://google.com'>список команд</a>\n"
        "<b>/about</b> - про нас"
    )
    await message.answer(help_text, parse_mode="HTML",
                         reply_markup=get_main_reply_keyboard())




@router.message(Command("about"))
async def about(message: Message):
    await message.answer(f"Мы занимаемся продажей бананов. Тебе интересно узнать о нас поподробнее {message.from_user.full_name}?",
                         reply_markup=get_main_inline_keyboard())


@router.message()
async def start(message: Message):
    await message.answer("Вы отправили неправильную команду")
