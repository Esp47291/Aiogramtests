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
from aiogram.fsm.state import State, StatesGroup
from forms.user import Form
from aiogram.fsm.context import FSMContext


router = Router()

@router.message(Command("start"))
async def start (message: Message, state: FSMContext):
    await message.answer("Давайте начнём заполнять анкету!\nСперва введите ваше имя:")
    await state.set_state(Form.name)


@router.message(Command("cancel"))
async def cancel_form(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Анкета отклонена")

@router.message(Form.age, F.text)
async def process_age(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Возраст должен быть числом")
        return

    if int(message.text) < 1 or int(message.text) > 100:
        await message.answer("Возраст должен быть от 1 до 100")
        return

    await state.update_data(age=int(message.text))

    await message.answer("Отлично!\nА теперь введите ваш возраст:")
    await state.set_state(Form.age)


@router.message(Form.email, F.text)
async def process_email(message: Message, state: FSMContext):
    email_text =   message.text
    if "@" not in email_text or "." not in email_text:
        await message.answer("Email неккоректный")
        return

    await state.update_data(email=email_text)

    await message.answer("Отлично!\nА теперь введите ваш email:")
    await state.set_state(Form.email)


@router.message(Form.city, F.text)
async def process_city(message: Message, state: FSMContext):
    city_text = message.text

    await state.update_data(city=city_text)

    await message.answer("Отлично!\nА теперь введите ваш город:")
    await state.set_state(Form.city)


    data = await state.get_data()
    name = data["name"]
    age = data["age"]
    email = data["email"]
    city = data["city"]

    await message.answer(f"Анкета готова!\nИмя:{name}\nВозраст:{age}\n Email:{email}\nГород:{city}")
    await state.clear()

