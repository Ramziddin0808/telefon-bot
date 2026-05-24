from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup,InlineKeyboardButton

def phone():
    phone_btn = ReplyKeyboardMarkup(
       keyboard=[
        [
            KeyboardButton(
                text="📞 Telefon raqam yuborish",
                request_contact=True
            )
        ]
    ],resize_keyboard=True, one_time_keyboard=True
)
    return phone_btn

def telegram_kanal():
    kanal_btn = InlineKeyboardMarkup(
        inline_keyboard=[
        [
            InlineKeyboardButton(
                text="📢 Kanalga o'tish",
                url="https://t.me/telefonmarket52",
            )
        ],
        [
            InlineKeyboardButton(
                text="✅ Obuna bo'ldim",
                callback_data="check_sub"
            )
        ]
    ]
)   
    return kanal_btn

def admin_btn():
    admin_k = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Reklama")
            ]
        ],
        resize_keyboard=True
    )
    return admin_k

def user_btn():
    user_k = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="telefoni sotish")
            ]
        ],
        resize_keyboard=True
    )
    return user_k


def ram_btn():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="4 GB",
                    callback_data="ram_4_GB"
                ),
                InlineKeyboardButton(
                    text="6 GB",
                    callback_data="ram_6_GB"
                )
            ],
            [
                InlineKeyboardButton(
                    text="8 GB",
                    callback_data="ram_8_GB"
                ),
                InlineKeyboardButton(
                    text="16 GB",
                    callback_data="ram_16_GB")
            ]
        ]
    )

    return keyboard

def memory_btn():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="64 GB",
                    callback_data="memory_64_GB"
                ),
                InlineKeyboardButton(
                    text="128 GB",
                    callback_data="memory_128_GB"
                )
            ],
            [
                InlineKeyboardButton(
                    text="256 GB",
                    callback_data="memory_256_GB"
                ),
                InlineKeyboardButton(
                    text="512 GB",
                    callback_data="memory_512_GB"
                )
            ],
            [
                InlineKeyboardButton(
                    text="1 TB ",
                    callback_data="memory_1_TB"
                )
            ]
        ]
    )

    return keyboard

def ekran_btn():
    ekran_k = InlineKeyboardMarkup(
        inline_keyboard=[
        [
            InlineKeyboardButton(
                text= "🟢 ideal",
                callback_data="screan_ideal"
            )
        ],
        [
            InlineKeyboardButton(
                text="🟡 chiziq bor",
                callback_data="screan_chiziq"
            )
        ],
        [
            InlineKeyboardButton(
                text="🔴 singan",
                callback_data="screan_singan"
            )
        ]
        ]
    )
    return ekran_k

def battery_btn():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔋 Zo'r",
                    callback_data="battery_good"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🟡 O'rtacha",
                    callback_data="battery_medium"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🔴 Tez tugaydi",
                    callback_data="battery_bad"
                )
            ]
        ]
    )

    return keyboard
def admin_price_btn(user_id):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💰 Narx aytish",
                    callback_data=f"price_{user_id}"
                )
            ]
        ]
    )

    return keyboard