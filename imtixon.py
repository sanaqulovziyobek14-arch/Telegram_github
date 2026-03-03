import asyncio
import logging
import sys
import datetime

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message

from config import settings

# from main import make_region_inline_btns
# from models import Region, District

dp = Dispatcher()
ADMIN_ID = 514411336

# @dp.message(CommandStart())
# async def start_handler(message: Message,bot:Bot) -> None:
#     await message.answer('Xush kelibsiz!')
#     text = f"{message.from_user.id}\nXabar: {message.text}"
#     await bot.send_message(ADMIN_ID, text)
#     ikm = make_region_inline_btns()
#     await message.answer('Viloyatlar', reply_markup=ikm.as_markup())

class Form(StatesGroup):
    first_name = State()
    birth_date = State()
    phone = State()


@dp.message(CommandStart())
async def command_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.first_name )
    await message.answer('Xush kelibsiz 😊')
    await message.answer('Ismingizni kiriting')


@dp.message(Form.first_name)
async def handle_first_receive(message: Message, state: FSMContext):
    first_name = message.text
    if first_name.replace("'", '').isalpha():
        await state.update_data(first_name=first_name.title())
        await state.set_state(Form.birth_date)
        await message.answer('Tugilgan kuninigizni  kiriting')
    else:
        await message.answer('Ism togri kiriting')


@dp.message(Form.birth_date)
async def command_birth_date(message: Message, state: FSMContext) -> None:
    birth_date = message.text
    await state.update_data(birth_date=message.text)
    await state.set_state(Form.phone)
    await message.answer("Telefon nomeringizni kiriting <--(+998.........")

@dp.message(Form.phone)
async def command_phone(message: Message, state: FSMContext) -> None:
    await state.update_data(phone=message.text)
    data = await state.update_data()
    text = (f"<b>Ismi:<b> {data['first_name']}\n"
            f"<b>Tug'ilgan kuni:<b> {data['birth_date']}\n"
            f"<b>Telefon raqami:<b> {data} 'phone'\n"
            f"<b>Telegram ID:<b> {message.from_user_id}\n")
    await message.answer(data['phone'] ,caption=text)


async def main() -> None:
    bot = Bot(settings.TELEGRAM_BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())