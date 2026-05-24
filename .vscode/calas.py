from aiogram.fsm.state import State ,StatesGroup
from aiogram.fsm.context import FSMContext
import asyncio
class telefon(StatesGroup):
    phone = State()

class reklama(StatesGroup):
    image = State()
    text = State()

class telefon_sotish(StatesGroup):
    image = State()
    rama = State()
    memory = State()
    ekran = State()
    yomkast = State()
    batareyka = State()

class AdminState(StatesGroup):
    price = State()
