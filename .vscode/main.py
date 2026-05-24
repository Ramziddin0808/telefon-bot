from aiogram import Bot, Dispatcher, types ,F
from aiogram.fsm.context import FSMContext
import asyncio
from aiogram.types import Message,CallbackQuery
from  database import Database
from calas import StatesGroup,telefon , reklama, telefon_sotish, AdminState
from keyboards import phone, telegram_kanal, admin_btn, user_btn,ram_btn , memory_btn, ekran_btn,battery_btn,admin_price_btn
import os
from dotenv import load_dotenv

load_dotenv()
db = Database()
db.create_table()
os.getenv("TOKEN")

ADMINS = [8165746493]
CHANEL = -1003794646588
TOKEN = os.getenv("TOKEN")
dp = Dispatcher()
bot = Bot(token=TOKEN)



#------------------ user ---------------------
@dp.message(F.text == "/start")
async def start(message: Message, state: FSMContext):

    user_id = message.from_user.id

    member = await bot.get_chat_member(
        chat_id=CHANEL,
        user_id=user_id
    )

    # Kanal tekshirish
    if member.status in ["left", "kicked"]:

        await message.answer(
            "Botdan foydalanish uchun kanalga obuna bo'ling:",
            show_alert=True,
            reply_markup=telegram_kanal()
        )

        return

    user = db.check_user(str(user_id))

    if user:
        await message.answer(
            f"Assalomu aleykum {message.from_user.full_name}",reply_markup=user_btn()
        )

    else:
        await message.answer(
            f"Siz hali ro'yxatdan o'tmagansiz {message.from_user.full_name}",
            reply_markup=phone()
        )

        await state.set_state(telefon.phone)

@dp.message(telefon.phone, F.contact)
async def phone2(message:Message,state:FSMContext):
    phone = message.contact.phone_number
    full_name = message.from_user.full_name
    user_id  = message.from_user.id
    db.add_user(str(user_id),phone, full_name)
    await message.answer("Ro'yxaton o'tingiz")
    await state.clear()


#--------------- kanalga obuna -----------------
@dp.callback_query(F.data == "check_sub")
async def check_sub(callback: CallbackQuery):

    user_id = callback.from_user.id

    member = await bot.get_chat_member(
        chat_id=CHANEL,
        user_id=user_id
    )

    if member.status in ["left", "kicked"]:

        await callback.answer(
            "Siz hali obuna bo'lmagansiz",
            show_alert=True
        )

    else:
        await callback.message.answer(
            "✅ Obuna tasdiqlandi"
        )

        await callback.answer()

#------------- telefon sotish -----------
@dp.message(F.text == "telefoni sotish")
async def sotish(message:Message,state:FSMContext):
    user_id = message.from_user.id
    user = db.check_user(str(user_id))
    if user:
        await message.answer(
            f"📸 telefoni rasmini yuboring"
        )
        await state.set_state(telefon_sotish.image)

    else:
        await message.answer(
            f"Siz hali ro'yxatdan o'tmagansiz {message.from_user.full_name}",
            reply_markup=phone()
        )

        await state.set_state(telefon.phone)

@dp.message(telefon_sotish.image, F.photo)
async def get_photo(message: Message, state: FSMContext):

    photo = message.photo[-1].file_id

    await state.update_data(photo=photo)

    
    await message.answer(
        "📱 Telefon RAM variantini tanlang",
        reply_markup=ram_btn())
    await state.set_state(telefon_sotish.rama)

@dp.callback_query(F.data.startswith("ram_"))
async def ram_choose(callback: CallbackQuery, state: FSMContext):

    ram = callback.data.replace("ram_", "")

    await state.update_data(ram=ram)

    await callback.message.answer(
        "💾 Telefon xotirasini tanlang",
        reply_markup=memory_btn()
    )

    await state.set_state(telefon_sotish.memory)

    await callback.answer()


@dp.callback_query(telefon_sotish.memory, F.data.startswith("memory_"))
async def memory_choose(callback: CallbackQuery, state: FSMContext):

    memory = callback.data.replace("memory_", "")

    await state.update_data(memory=memory)

    data = await state.get_data()

    await callback.message.answer(
        f"📱 telefoni ekranini ayting",
        reply_markup=ekran_btn()
    )
    await state.set_state(telefon_sotish.ekran)
    await callback.answer()

    

@dp.callback_query(telefon_sotish.ekran, F.data.startswith("screan_"))
async def yomkast_choose(callback: CallbackQuery, state: FSMContext):

    ekran = callback.data.replace("screan_", "")

    await state.update_data(ekran=ekran)

    data = await state.get_data()

    await callback.message.answer(
        f"📱 telefoni yomkastini ayting",
        reply_markup=battery_btn()
    )
    await state.set_state(telefon_sotish.yomkast)
    await callback.answer()


@dp.callback_query(telefon_sotish.yomkast, F.data.startswith("battery_"))
async def battery_choose(callback: CallbackQuery, state: FSMContext):

    battery = callback.data.replace("battery_", "")

    await state.update_data(yomkast=battery)

    data = await state.get_data()
    user = db.check_user(str(callback.from_user.id))

    phone = user[2]

    text = f"""
📱 Yangi telefon sotuvga qo'shildi

👤 User: {callback.from_user.full_name}
📞 Telefon: {phone}
🆔 ID: {callback.from_user.id}

📲 RAM: {data['ram']}
💾 Xotira: {data['memory']}
🖥 Ekran: {data['ekran']}
🔋 Yomkast: {battery}
"""

    # Adminga yuborish
    await bot.send_photo(
        chat_id=ADMINS[0],
        photo=data['photo'],
        caption=text,
        reply_markup=admin_price_btn(callback.from_user.id)
    )

    # Foydalanuvchiga
    await callback.message.answer(
        "✅ Ma'lumot adminga yuborildi"
    )

    await callback.answer()

    await state.clear()
#----------------- admin -------------------
@dp.message(F.text == "/admin")
async def admin(message:Message):
    user_id = message.from_user.id
    if user_id in ADMINS:
        await message.answer(f"admin paneliga hush kelibsiz {message.from_user.full_name}",reply_markup=admin_btn())
    else:
        pass

@dp.callback_query(F.data.startswith("price_"))
async def ask_price(callback: CallbackQuery, state: FSMContext):

    user_id = callback.data.replace("price_", "")

    msg = callback.message

    # TEXT + PHOTO SAFE CHECK
    text = msg.caption or msg.text or ""

    if msg.photo:
        photo = msg.photo[-1].file_id
    else:
        await callback.message.answer("❌ Bu postda rasm yo‘q")
        return

    await state.update_data(
        user_id=user_id,
        text=text,
        photo=photo
    )

    data = await state.get_data()
    print("AFTER UPDATE:", data)

    await callback.message.answer("💰 Narxni yuboring")
    await state.set_state(AdminState.price)

    await callback.answer()

@dp.message(AdminState.price)
async def send_price(message: Message, state: FSMContext):

    data = await state.get_data()

    user_id = data.get("user_id")
    text = data.get("text", "")
    photo = data.get("photo")

    price = message.text

    final_text = f"{text}\n\n💰 Narxi: {price}"

    # USERGA
    await bot.send_photo(
        chat_id=user_id,
        photo=photo,
        caption=final_text
    )

    # KANALGA (ENG MUHIM QISM)
    await bot.send_photo(
        chat_id=CHANEL,
        photo=photo,
        caption=final_text
    )

    await message.answer("✅ User va kanalga yuborildi")
    await state.clear()

#------------------- REKLAMA -----------------------
@dp.message(F.text == "Reklama")
async def reklama_start(message: types.Message, state: FSMContext):

    if message.from_user.id not in ADMINS:
        return

    await message.answer("Rasm yuboring")
    await state.set_state(reklama.image)

@dp.message(reklama.image, F.photo)
async def reklama_image(message: types.Message, state: FSMContext):

    image = message.photo[-1].file_id

    await state.update_data(image=image)

    await message.answer("Text yuboring")
    await state.set_state(reklama.text)

@dp.message(reklama.text)
async def reklama_text(message: types.Message, state: FSMContext):

    text = message.text

    data = await state.get_data()

    image = data["image"]

    users = db.get_students()

    success = 0

    for user in users:

        try:
            await bot.send_photo(
                chat_id=user[1],
                photo=image,
                caption=text
            )

            success += 1

        except:
            pass

    await message.answer(
        f"✅ Reklama {success} ta userga yuborildi"
    )

    await state.clear()


    


async def main():
    print("bot ishladi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())


