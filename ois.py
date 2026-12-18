import asyncio
import random
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart, CommandObject
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ReplyKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardRemove,
    BotCommand,
)
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

# ==========================================
# 1. CONFIG (Token va Admin ID)
# ==========================================
TOKEN = "9045011712:AAGxFbNJ74RVTtFzO2iHNqILge3tuLJlDgk"
ADMIN_ID = 123456789  # O'zingizning Telegram ID raqamingizni yozing

# ==========================================
# 2. MATNLAR (3 tilda: 0-uz, 1-ru, 2-en)
# ==========================================
TIL_NOMI = ("🇺🇿 O'zbekcha", "🇷🇺 Русский", "🇬🇧 English")

TIL_TANLA = "Tilni tanlang / Выберите язык / Choose language"
TIL_SAQLANDI = (
    "✅ Til: o'zbekcha",
    "✅ Язык: русский",
    "✅ Language: English",
)

ISM_SORA = (
    "Ismingizni yozing (masalan: Ali Valiyev):",
    "Введите ваше имя (например: Али Валиев):",
    "Enter your name (e.g., Ali Valiyev):",
)
ISM_XATO = (
    "⚠️ Ism faqat harflardan iborat bo'lsin (2–30 ta belgi).",
    "⚠️ Имя должно содержать только буквы (2–30 символов).",
    "⚠️ Name must contain only letters (2–30 characters).",
)
ISM_SAQLANDI = (
    "✅ Ism saqlandi: {}",
    "✅ Имя сохранено: {}",
    "✅ Name saved: {}",
)

SINF_SORA = (
    "Nechanchi sinfda o'qiysiz?",
    "В каком классе вы учитесь?",
    "Which grade are you in?",
)
SINF_TUGMA = ("{}-sinf", "{}-класс", "Grade {}")

TEL_SORA = (
    "📱 Telefon raqamingizni pastdagi tugma orqali yuboring:",
    "📱 Отправьте свой номер телефона с помощью кнопки ниже:",
    "📱 Send your phone number using the button below:",
)
TEL_TUGMA = ("📱 Raqamni yuborish", "📱 Отправить номер", "📱 Send number")
TEL_XATO = (
    "⚠️ Pastdagi «📱 Raqamni yuborish» tugmasini bosing.",
    "⚠️ Нажмите кнопку «📱 Отправить номер» ниже.",
    "⚠️ Please press the «📱 Send number» button below.",
)
TEL_BEGONA = (
    "⚠️ Faqat o'zingizning raqamingizni yuboring!",
    "⚠️ Отправьте только свой номер телефона!",
    "⚠️ Please send only your own phone number!",
)

ROYXAT_TUGADI = (
    "✅ Ro'yxatdan o'tdingiz!",
    "✅ Вы зарегистрированы!",
    "✅ Registration completed!",
)
SALOM = (
    "Assalomu alaykum, {}! Bo'limni tanlang:",
    "Здравствуйте, {}! Выберите раздел:",
    "Hello, {}! Choose a section:",
)
AVVAL_ROYXAT = (
    "⚠️ Avval ro'yxatdan o'ting: /start",
    "⚠️ Сначала зарегистрируйтесь: /start",
    "⚠️ Please register first: /start",
)

TUGMA_JADVAL = ("📅 Dars jadvali", "📅 Расписание", "📅 Timetable")
TUGMA_VAZIFA = ("📄 Uy vazifasi", "📄 Домашнее задание", "📄 Homework")
TUGMA_VIKTORINA = ("🧠 Viktorina", "🧠 Викторина", "🧠 Quiz")
TUGMA_REYTING = ("🏆 Reyting", "🏆 Рейтинг", "🏆 Rating")
TUGMA_KALK = ("🧮 Kalkulyator", "🧮 Калькулятор", "🧮 Calculator")
TUGMA_MASLAHAT = ("💡 Kun maslahati", "💡 Совет дня", "💡 Tip of the day")
TUGMA_PROFIL = ("👤 Profil", "👤 Профиль", "👤 Profile")
TUGMA_SOZLAMA = ("⚙️ Sozlamalar", "⚙️ Настройки", "⚙️ Settings")
TUGMA_ADMIN = ("✉️ Adminga yozish", "✉️ Написать админу", "✉️ Message admin")
TUGMA_YORDAM = ("ℹ️ Yordam", "ℹ️ Помощь", "ℹ️ Help")

MENYU_TANLA = ("Bo'limni tanlang:", "Выберите раздел:", "Choose a section:")
BEKOR_QILINDI = ("↩️ Bekor qilindi.", "↩️ Отменено.", "↩️ Cancelled.")
TUSHUNMADIM = (
    "❓ Tushunmadim. Menyudan tanlang yoki /help ni bosing.",
    "❓ Не понял. Выберите из меню или нажмите /help.",
    "❓ I didn't understand. Choose from the menu or press /help.",
)
YORDAM_MATN = (
    "ℹ️ Buyruqlar:\n/start — Boshlash\n/til — Tilni o'zgartirish\n/profil — Profil\n/bekor — Jarayonni bekor qilish\n/help — Yordam",
    "ℹ️ Команды:\n/start — Начать\n/til — Сменить язык\n/profil — Профиль\n/bekor — Отменить действие\n/help — Помощь",
    "ℹ️ Commands:\n/start — Start\n/til — Change language\n/profil — Profile\n/bekor — Cancel action\n/help — Help",
)

PROFIL_MATN = (
    "👤 Profil\nIsm: {}\nSinf: {}\nTelefon: {}\nViktorina rekordi: {} ball\nTil: {}",
    "👤 Профиль\nИмя: {}\nКласс: {}\nТелефон: {}\nРекорд викторины: {} баллов\nЯзык: {}",
    "👤 Profile\nName: {}\nGrade: {}\nPhone: {}\nQuiz record: {} points\nLanguage: {}",
)
SOZLAMA_MATN = ("⚙️ Sozlamalar:", "⚙️ Настройки:", "⚙️ Settings:")
SOZLAMA_TIL = ("🌐 Tilni o'zgartirish", "🌐 Сменить язык", "🌐 Change language")
SOZLAMA_ISM = ("✏️ Ismni o'zgartirish", "✏️ Изменить имя", "✏️ Change name")

KUNLAR = (
    ("Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba"),
    ("Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота"),
    ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"),
)
JADVAL_TANLA = (
    "📅 Hafta kunini tanlang:",
    "📅 Выберите день недели:",
    "📅 Choose a day of the week:",
)
JADVAL = (
    "1. Matematika\n2. Ona tili\n3. Ingliz tili\n4. Informatika\n5. Jismoniy tarbiya",
    "1. Algebra\n2. Fizika\n3. Tarix\n4. Adabiyot\n5. Biologiya",
    "1. Kimyo\n2. Ingliz tili\n3. Geometriya\n4. Geografiya\n5. Informatika",
    "1. Fizika\n2. Ona tili\n3. Matematika\n4. Rus tili\n5. Chizmachilik",
    "1. Tarix\n2. Ingliz tili\n3. Algebra\n4. Biologiya\n5. Texnologiya",
    "1. Adabiyot\n2. Geometriya\n3. Informatika\n4. Tarbiya",
)

VAZIFA_YOQ = (
    "📄 Hozircha uy vazifasi yo'q.",
    "📄 Пока нет домашних заданий.",
    "📄 No homework yet.",
)
VAZIFA_SARLAVHA = ("📄 Uy vazifalari:", "📄 Домашние задания:", "📄 Homework list:")

VIK_SAVOL = (
    "❓ {}-savol (5 tadan): {} = ?",
    "❓ Вопрос {} (из 5): {} = ?",
    "❓ Question {} (of 5): {} = ?",
)
VIK_TOGRI = ("✅ To'g'ri!", "✅ Правильно!", "✅ Correct!")
VIK_XATO = (
    "❌ Noto'g'ri. Javob: {}",
    "❌ Неправильно. Ответ: {}",
    "❌ Wrong. Answer: {}",
)
VIK_TUGADI = (
    "🏁 Viktorina tugadi! Natija: {}/5\nRekord: {} ball",
    "🏁 Викторина окончена! Результат: {}/5\nРекорд: {} баллов",
    "🏁 Quiz finished! Score: {}/5\nRecord: {} points",
)

REYTING_SARLAVHA = ("🏆 Eng yaxshi 5 o'quvchi:", "🏆 Топ-5 учеников:", "🏆 Top 5 students:")
REYTING_YOQ = (
    "🏆 Hali reytingda hech kim yo'q.",
    "🏆 В рейтинге пока никого нет.",
    "🏆 No one is in the ranking yet.",
)

KALK_SORA = (
    "🧮 Misol yozing (masalan: 12 + 7 yoki 7 / 2).\nChiqish uchun /bekor yozing:",
    "🧮 Напишите пример (например: 12 + 7 или 7 / 2).\nДля выхода напишите /bekor:",
    "🧮 Enter an expression (e.g., 12 + 7 or 7 / 2).\nSend /bekor to exit:",
)
KALK_XATO = (
    "⚠️ Shunday yozing: son amal son (masalan: 12 + 7)",
    "⚠️ Пишите так: число знак число (например: 12 + 7)",
    "⚠️ Write like this: number operator number (e.g., 12 + 7)",
)
KALK_NOL = (
    "⚠️ Nolga bo'lib bo'lmaydi!",
    "⚠️ На ноль делить нельзя!",
    "⚠️ Cannot divide by zero!",
)

MASLAHATLAR = (
    (
        "💡 Har kuni kamida 20 daqiqa kitob o'qing.",
        "💡 Читайте книги хотя бы 20 минут каждый день.",
        "💡 Read books for at least 20 minutes every day.",
    ),
    (
        "💡 Dars tayyorlayotganda telefondan uzoqroq turing.",
        "💡 Во время учебы держите телефон подальше.",
        "💡 Keep your phone away while studying.",
    ),
    (
        "💡 Uyqu rejimiga amal qiling — miya dam olishi kerak.",
        "💡 Соблюдайте режим сна — мозгу нужен отдых.",
        "💡 Stick to a sleep schedule — your brain needs rest.",
    ),
    (
        "💡 Tushunmagan mavzuni o'qituvchidan so'rashdan tortinmang.",
        "💡 Не стесняйтесь спрашивать учителя, если что-то непонятно.",
        "💡 Don't hesitate to ask your teacher if something isn't clear.",
    ),
    (
        "💡 Maqsadlaringizni qog'ozga yozib boring.",
        "💡 Записывайте свои цели на бумаге.",
        "💡 Write down your goals on paper.",
    ),
)

ADMINGA_SORA = (
    "✉️ Adminga xabaringizni yozing (chiqish: /bekor):",
    "✉️ Напишите сообщение админу (выход: /bekor):",
    "✉️ Write your message to admin (exit: /bekor):",
)
ADMINGA_KETDI = (
    "✅ Xabaringiz adminga yuborildi!",
    "✅ Ваше сообщение отправлено админу!",
    "✅ Your message has been sent to the admin!",
)
FAQAT_ADMIN = (
    "⛔ Bu buyruq faqat admin uchun.",
    "⛔ Эта команда только для администратора.",
    "⛔ This command is for admin only.",
)

# ==========================================
# 3. BOT MANTIG'I VA HANDLERLAR
# ==========================================
dp = Dispatcher()

ID, TIL, ISM, SINF, TEL, REKORD = 0, 1, 2, 3, 4, 5
FOYDALANUVCHILAR = []
OYINLAR = []
VAZIFALAR = []


class Royxat(StatesGroup):
    ism = State()
    sinf = State()
    telefon = State()


class IsmOzgartirish(StatesGroup):
    ism = State()


class Kalkulyator(StatesGroup):
    misol = State()


class Adminga(StatesGroup):
    xabar = State()


def topish(user_id):
    for f in FOYDALANUVCHILAR:
        if f[ID] == user_id:
            return f
    return None


def foydalanuvchi(user_id):
    f = topish(user_id)
    if f is None:
        f = [user_id, 0, "", 0, "", 0]
        FOYDALANUVCHILAR.append(f)
    return f


def royxatdan_otgan(user_id):
    f = topish(user_id)
    if f is None:
        return False
    return f[TEL] != ""


def oyin_topish(user_id):
    for o in OYINLAR:
        if o[0] == user_id:
            return o
    return None


def til_tugmalari():
    tugmalar = []
    for i in range(3):
        tugmalar.append(InlineKeyboardButton(text=TIL_NOMI[i], callback_data=f"til_{i}"))
    return InlineKeyboardMarkup(inline_keyboard=[tugmalar])


def sinf_tugmalari(til):
    qator1 = []
    qator2 = []
    for s in range(5, 9):
        qator1.append(InlineKeyboardButton(text=SINF_TUGMA[til].format(s), callback_data=f"sinf_{s}"))
    for s in range(9, 12):
        qator2.append(InlineKeyboardButton(text=SINF_TUGMA[til].format(s), callback_data=f"sinf_{s}"))
    return InlineKeyboardMarkup(inline_keyboard=[qator1, qator2])


def asosiy_menyu(til):
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=TUGMA_JADVAL[til]), KeyboardButton(text=TUGMA_VAZIFA[til])],
            [KeyboardButton(text=TUGMA_VIKTORINA[til]), KeyboardButton(text=TUGMA_REYTING[til])],
            [KeyboardButton(text=TUGMA_KALK[til]), KeyboardButton(text=TUGMA_MASLAHAT[til])],
            [KeyboardButton(text=TUGMA_PROFIL[til]), KeyboardButton(text=TUGMA_SOZLAMA[til])],
            [KeyboardButton(text=TUGMA_ADMIN[til]), KeyboardButton(text=TUGMA_YORDAM[til])],
        ],
        resize_keyboard=True,
    )


def kun_tugmalari(til):
    qatorlar = []
    for i in range(0, 6, 2):
        qatorlar.append([
            InlineKeyboardButton(text=KUNLAR[til][i], callback_data=f"kun_{i}"),
            InlineKeyboardButton(text=KUNLAR[til][i + 1], callback_data=f"kun_{i + 1}"),
        ])
    return InlineKeyboardMarkup(inline_keyboard=qatorlar)


def sozlama_tugmalari(til):
    return InlineKeyboardMarkup(
        inline_keyboard=[[
            InlineKeyboardButton(text=SOZLAMA_TIL[til], callback_data="sozlama_til"),
            InlineKeyboardButton(text=SOZLAMA_ISM[til], callback_data="sozlama_ism"),
        ]]
    )


@dp.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    f = foydalanuvchi(message.from_user.id)
    if royxatdan_otgan(message.from_user.id):
        t = f[TIL]
        await message.answer(SALOM[t].format(f[ISM]), reply_markup=asosiy_menyu(t))
    else:
        await message.answer(TIL_TANLA, reply_markup=til_tugmalari())


@dp.message(Command("bekor"))
async def cmd_bekor(message: Message, state: FSMContext):
    await state.clear()
    f = foydalanuvchi(message.from_user.id)
    t = f[TIL]
    if royxatdan_otgan(message.from_user.id):
        await message.answer(BEKOR_QILINDI[t], reply_markup=asosiy_menyu(t))
    else:
        await message.answer(BEKOR_QILINDI[t], reply_markup=ReplyKeyboardRemove())


@dp.message(Command("help"))
async def cmd_help(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    await message.answer(YORDAM_MATN[t])


@dp.message(Command("til"))
async def cmd_til(message: Message):
    await message.answer(TIL_TANLA, reply_markup=til_tugmalari())


@dp.message(Command("profil"))
async def cmd_profil(message: Message):
    await profil_korsat(message)


@dp.message(Command("statistika"))
async def cmd_statistika(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    if message.from_user.id != ADMIN_ID:
        await message.answer(FAQAT_ADMIN[t])
        return
    jami = len(FOYDALANUVCHILAR)
    otgan = 0
    uz, ru, en = 0, 0, 0
    for f in FOYDALANUVCHILAR:
        if f[TEL] != "":
            otgan += 1
        if f[TIL] == 0:
            uz += 1
        else:
            if f[TIL] == 1:
                ru += 1
            else:
                en += 1
    await message.answer(
        f"📊 Jami: {jami}, Ro'yxatdan o'tgan: {otgan}\n"
        f"UZ: {uz} | RU: {ru} | GB: {en}\n"
        f"📄 Uy vazifalari: {len(VAZIFALAR)}"
    )


@dp.message(Command("vazifa"))
async def cmd_vazifa(message: Message, command: CommandObject):
    t = foydalanuvchi(message.from_user.id)[TIL]
    if message.from_user.id != ADMIN_ID:
        await message.answer(FAQAT_ADMIN[t])
        return
    if command.args is None or command.args.strip() == "":
        await message.answer("Yozilishi: /vazifa matn")
        return
    VAZIFALAR.append(command.args.strip())
    await message.answer(f"✅ Qo'shildi. Jami: {len(VAZIFALAR)}")


@dp.message(Command("tozala"))
async def cmd_tozala(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    if message.from_user.id != ADMIN_ID:
        await message.answer(FAQAT_ADMIN[t])
        return
    VAZIFALAR.clear()
    await message.answer("🗑 Barcha uy vazifalari o'chirildi.")


@dp.message(Command("elon"))
async def cmd_elon(message: Message, command: CommandObject):
    t = foydalanuvchi(message.from_user.id)[TIL]
    if message.from_user.id != ADMIN_ID:
        await message.answer(FAQAT_ADMIN[t])
        return
    if command.args is None or command.args.strip() == "":
        await message.answer("Yozilishi: /elon matn")
        return
    soni = 0
    for f in FOYDALANUVCHILAR:
        if f[TEL] != "":
            try:
                await message.bot.send_message(f[ID], f"📢 {command.args}")
                soni += 1
            except Exception:
                pass
    await message.answer(f"✅ {soni} kishiga yuborildi.")


@dp.callback_query(F.data.startswith("til_"))
async def til_tanlandi(callback: CallbackQuery, state: FSMContext):
    t = int(callback.data.split("_")[1])
    f = foydalanuvchi(callback.from_user.id)
    f[TIL] = t
    await callback.answer()
    await callback.message.edit_text(TIL_SAQLANDI[t])
    if royxatdan_otgan(callback.from_user.id):
        await callback.message.answer(MENYU_TANLA[t], reply_markup=asosiy_menyu(t))
    else:
        await state.set_state(Royxat.ism)
        await callback.message.answer(ISM_SORA[t], reply_markup=ReplyKeyboardRemove())


@dp.message(Royxat.ism)
async def royxat_ism(message: Message, state: FSMContext):
    f = foydalanuvchi(message.from_user.id)
    t = f[TIL]
    if not message.text:
        await message.answer(ISM_XATO[t])
        return
    ism = message.text.strip()
    if len(ism) < 2 or len(ism) > 30 or not ism.replace(" ", "").isalpha():
        await message.answer(ISM_XATO[t])
        return
    f[ISM] = ism
    await state.set_state(Royxat.sinf)
    await message.answer(SINF_SORA[t], reply_markup=sinf_tugmalari(t))


@dp.callback_query(F.data.startswith("sinf_"))
async def royxat_sinf(callback: CallbackQuery, state: FSMContext):
    f = foydalanuvchi(callback.from_user.id)
    t = f[TIL]
    sinf = int(callback.data.split("_")[1])
    f[SINF] = sinf
    await callback.answer()
    await callback.message.edit_text(SINF_TUGMA[t].format(sinf))
    await state.set_state(Royxat.telefon)
    tel_menyu = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=TEL_TUGMA[t], request_contact=True)]],
        resize_keyboard=True,
    )
    await callback.message.answer(TEL_SORA[t], reply_markup=tel_menyu)


@dp.message(Royxat.telefon, F.contact)
async def royxat_telefon(message: Message, state: FSMContext):
    f = foydalanuvchi(message.from_user.id)
    t = f[TIL]
    if message.contact.user_id != message.from_user.id:
        await message.answer(TEL_BEGONA[t])
        return
    f[TEL] = message.contact.phone_number
    await state.clear()
    await message.answer(ROYXAT_TUGADI[t])
    await message.answer(SALOM[t].format(f[ISM]), reply_markup=asosiy_menyu(t))


@dp.message(Royxat.telefon)
async def royxat_telefon_xato(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    await message.answer(TEL_XATO[t])


@dp.message(IsmOzgartirish.ism)
async def ism_ozgartir_qabul(message: Message, state: FSMContext):
    f = foydalanuvchi(message.from_user.id)
    t = f[TIL]
    if not message.text:
        await message.answer(ISM_XATO[t])
        return
    ism = message.text.strip()
    if len(ism) < 2 or len(ism) > 30 or not ism.replace(" ", "").isalpha():
        await message.answer(ISM_XATO[t])
        return
    f[ISM] = ism
    await state.clear()
    await message.answer(ISM_SAQLANDI[t].format(ism), reply_markup=asosiy_menyu(t))


@dp.message(Kalkulyator.misol, F.text)
async def kalk_hisobla(message: Message, state: FSMContext):
    t = foydalanuvchi(message.from_user.id)[TIL]
    matn = message.text
    hamma_tugmalar = (
        TUGMA_JADVAL + TUGMA_VAZIFA + TUGMA_VIKTORINA + TUGMA_REYTING +
        TUGMA_KALK + TUGMA_MASLAHAT + TUGMA_PROFIL + TUGMA_SOZLAMA +
        TUGMA_ADMIN + TUGMA_YORDAM
    )
    if matn in hamma_tugmalar:
        await state.clear()
        await message.answer(BEKOR_QILINDI[t], reply_markup=asosiy_menyu(t))
        return

    qismlar = matn.split()
    if len(qismlar) != 3:
        await message.answer(KALK_XATO[t])
        return
    try:
        a = float(qismlar[0])
        amal = qismlar[1]
        b = float(qismlar[2])
    except ValueError:
        await message.answer(KALK_XATO[t])
        return

    if amal == "+":
        natija = a + b
    else:
        if amal == "-":
            natija = a - b
        else:
            if amal == "*":
                natija = a * b
            else:
                if amal == "/":
                    if b == 0:
                        await message.answer(KALK_NOL[t])
                        return
                    natija = a / b
                else:
                    await message.answer(KALK_XATO[t])
                    return

    if natija == int(natija):
        natija_str = str(int(natija))
    else:
        natija_str = str(round(natija, 4))
    await message.answer(f"🧮 {matn} = {natija_str}")


@dp.message(Adminga.xabar, F.text)
async def adminga_yubor(message: Message, state: FSMContext):
    f = foydalanuvchi(message.from_user.id)
    t = f[TIL]
    try:
        await message.bot.send_message(
            ADMIN_ID,
            f"📩 Xabar:\n{f[ISM]} ({f[SINF]}-sinf, id {f[ID]}):\n{message.text}"
        )
    except Exception:
        pass
    await state.clear()
    await message.answer(ADMINGA_KETDI[t], reply_markup=asosiy_menyu(t))


async def profil_korsat(message: Message):
    f = foydalanuvchi(message.from_user.id)
    t = f[TIL]
    if not royxatdan_otgan(message.from_user.id):
        await message.answer(AVVAL_ROYXAT[t])
        return
    await message.answer(
        PROFIL_MATN[t].format(f[ISM], f[SINF], f[TEL], f[REKORD], TIL_NOMI[t]),
        reply_markup=sozlama_tugmalari(t),
    )


@dp.message(F.text.in_(TUGMA_PROFIL))
async def tugma_profil(message: Message):
    await profil_korsat(message)


@dp.message(F.text.in_(TUGMA_SOZLAMA))
async def tugma_sozlama(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    await message.answer(SOZLAMA_MATN[t], reply_markup=sozlama_tugmalari(t))


@dp.callback_query(F.data == "sozlama_til")
async def cb_sozlama_til(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(TIL_TANLA, reply_markup=til_tugmalari())


@dp.callback_query(F.data == "sozlama_ism")
async def cb_sozlama_ism(callback: CallbackQuery, state: FSMContext):
    t = foydalanuvchi(callback.from_user.id)[TIL]
    await callback.answer()
    await state.set_state(IsmOzgartirish.ism)
    await callback.message.answer(ISM_SORA[t])


@dp.message(F.text.in_(TUGMA_YORDAM))
async def tugma_yordam(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    await message.answer(YORDAM_MATN[t])


@dp.message(F.text.in_(TUGMA_JADVAL))
async def tugma_jadval(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    await message.answer(JADVAL_TANLA[t], reply_markup=kun_tugmalari(t))


@dp.callback_query(F.data.startswith("kun_"))
async def cb_kun(callback: CallbackQuery):
    t = foydalanuvchi(callback.from_user.id)[TIL]
    kun = int(callback.data.split("_")[1])
    await callback.answer()
    await callback.message.edit_text(
        f"📅 {KUNLAR[t][kun]}\n\n{JADVAL[kun]}",
        reply_markup=kun_tugmalari(t),
    )


@dp.message(F.text.in_(TUGMA_VAZIFA))
async def tugma_vazifa(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    if len(VAZIFALAR) == 0:
        await message.answer(VAZIFA_YOQ[t])
        return
    matn = VAZIFA_SARLAVHA[t] + "\n"
    for i in range(len(VAZIFALAR)):
        matn += f"{i + 1}. {VAZIFALAR[i]}\n"
    await message.answer(matn)


@dp.message(F.text.in_(TUGMA_MASLAHAT))
async def tugma_maslahat(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    tanlangan = random.choice(MASLAHATLAR)
    await message.answer(tanlangan[t])


@dp.message(F.text.in_(TUGMA_KALK))
async def tugma_kalk(message: Message, state: FSMContext):
    t = foydalanuvchi(message.from_user.id)[TIL]
    await state.set_state(Kalkulyator.misol)
    await message.answer(KALK_SORA[t])


@dp.message(F.text.in_(TUGMA_ADMIN))
async def tugma_admin(message: Message, state: FSMContext):
    t = foydalanuvchi(message.from_user.id)[TIL]
    if not royxatdan_otgan(message.from_user.id):
        await message.answer(AVVAL_ROYXAT[t])
        return
    await state.set_state(Adminga.xabar)
    await message.answer(ADMINGA_SORA[t])


def yangi_savol(user_id):
    a = random.randint(2, 12)
    b = random.randint(2, 12)
    amal = random.choice(["+", "-", "*"])
    if amal == "+":
        javob = a + b
        misol = f"{a} + {b}"
    else:
        if amal == "-":
            javob = a - b
            misol = f"{a} - {b}"
        else:
            javob = a * b
            misol = f"{a} × {b}"

    variantlar = [javob]
    while len(variantlar) < 4:
        xato = javob + random.randint(-6, 6)
        if xato not in variantlar:
            variantlar.append(xato)
    random.shuffle(variantlar)

    tugmalar = []
    for v in variantlar:
        tugmalar.append(InlineKeyboardButton(text=str(v), callback_data=f"javob_{v}"))
    return misol, javob, InlineKeyboardMarkup(inline_keyboard=[tugmalar])


@dp.message(F.text.in_(TUGMA_VIKTORINA))
async def tugma_viktorina(message: Message):
    user_id = message.from_user.id
    t = foydalanuvchi(user_id)[TIL]
    if not royxatdan_otgan(user_id):
        await message.answer(AVVAL_ROYXAT[t])
        return
    eski = oyin_topish(user_id)
    if eski is not None:
        OYINLAR.remove(eski)
    misol, javob, kb = yangi_savol(user_id)
    OYINLAR.append([user_id, 1, 0, javob])
    await message.answer(VIK_SAVOL[t].format(1, misol), reply_markup=kb)


@dp.callback_query(F.data.startswith("javob_"))
async def cb_javob(callback: CallbackQuery):
    user_id = callback.from_user.id
    f = foydalanuvchi(user_id)
    t = f[TIL]
    o = oyin_topish(user_id)
    await callback.answer()
    if o is None:
        return
    tanlov = int(callback.data.split("_")[1])
    togri = o[3]
    if tanlov == togri:
        o[2] += 1
        natija_matn = VIK_TOGRI[t]
    else:
        natija_matn = VIK_XATO[t].format(togri)

    await callback.message.edit_text(f"{callback.message.text}\n{natija_matn}")

    if o[1] >= 5:
        ball = o[2]
        if ball > f[REKORD]:
            f[REKORD] = ball
        OYINLAR.remove(o)
        await callback.message.answer(VIK_TUGADI[t].format(ball, f[REKORD]))
    else:
        o[1] += 1
        misol, javob, kb = yangi_savol(user_id)
        o[3] = javob
        await callback.message.answer(VIK_SAVOL[t].format(o[1], misol), reply_markup=kb)


@dp.message(F.text.in_(TUGMA_REYTING))
async def tugma_reyting(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    nusxa = []
    for f in FOYDALANUVCHILAR:
        if f[REKORD] > 0:
            nusxa.append(f)
    if len(nusxa) == 0:
        await message.answer(REYTING_YOQ[t])
        return

    matn = REYTING_SARLAVHA[t] + "\n"
    medallar = ("🥇", "🥈", "🥉", "4.", "5.")
    soni = 0
    while len(nusxa) > 0 and soni < 5:
        eng_katta = nusxa[0]
        for x in nusxa:
            if x[REKORD] > eng_katta[REKORD]:
                eng_katta = x
        matn += f"{medallar[soni]} {eng_katta[ISM]} ({eng_katta[SINF]}-sinf) — {eng_katta[REKORD]}\n"
        nusxa.remove(eng_katta)
        soni += 1
    await message.answer(matn)


@dp.message()
async def boshqa_xabar(message: Message):
    t = foydalanuvchi(message.from_user.id)[TIL]
    await message.answer(TUSHUNMADIM[t])


async def main():
    bot = Bot(token=TOKEN)
    await bot.set_my_commands([
        BotCommand(command="start", description="Boshlash / Start"),
        BotCommand(command="til", description="Tilni o'zgartirish / Language"),
        BotCommand(command="profil", description="Profil / Profile"),
        BotCommand(command="bekor", description="Bekor qilish / Cancel"),
        BotCommand(command="help", description="Yordam / Help"),
    ])
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())