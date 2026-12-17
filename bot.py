from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "9066349352:AAFA29qoIFJ_Yx-d98oDMLKs85sMFwNVgnI"

# အင်္ဂလိပ်ဂဏန်းမှ မြန်မာဂဏန်းသို့ ပြောင်းရန်
MM_DIGITS = str.maketrans("0123456789", "၀၁၂၃၄၅၆၇၈၉")


def to_mm_num(n: int) -> str:
    return str(n).translate(MM_DIGITS)


def normalize_seat(text: str) -> str:
    return text.strip().replace(" ", "").lower()


PASSED_SEATS: set[str] = set()
QUALIFY_SEATS: set[str] = set()


def make_range(
    prefix: str,
    start: int,
    end: int,
    exclude: list[int] | None = None,
    qualify: list[int] | None = None,
    suffix: str = "(ync)",
) -> set[str]:
    excluded = set(exclude or [])
    qualified = set(qualify or [])
    seats = set()
    for n in range(start, end + 1):
        if n not in excluded:
            raw_seat = f"{prefix}{to_mm_num(n)}{suffix}"
            seat = normalize_seat(raw_seat)
            seats.add(seat)
            if n in qualified:
                QUALIFY_SEATS.add(seat)
    return seats


# ==========================================
# နှစ်အလိုက် / မေဂျာအလိုက် ခုံနံပါတ်များ
# နှစ် - ပ (1st), ဒု (2nd), တ (3rd), စ (4th)
# မေဂျာ - ဓ (ဓာတုဗေဒ), ရပ (ရူပဗေဒ), သခ (သင်္ချာ), သတ (သတ္တဗေဒ), ရခ (ရုက္ခဗေဒ), ပ (ပထဝီဝင်), အ (အင်္ဂလိပ်စာ), ဒ (ဒဿနိကဗေဒ), မ (မြန်မာစာ), သ (သမိုင်း)
# ==========================================
PASSED_SEATS = set()
QUALIFY_SEATS = set()

#--- ပထမနှစ် (ပ) ---
PASSED_SEATS |= make_range("ပ-ဓ-", 1, 16, exclude=[1,3,8,10,11,15])
PASSED_SEATS |= make_range("ပ-ရပ-", 1, 23, exclude=[2,3,5,8,10,12,13,14,15,16,17])
PASSED_SEATS |= make_range("ပ-သခ-", 1, 19, exclude=[2,5,6,7,9,11,13,14,15,17,20,])
PASSED_SEATS |= make_range("ပ-သတ-", 1, 6, exclude=[4])
PASSED_SEATS |= make_range("ပ-ရခ-", 1, 3, exclude=[1,2])

#--- ဒုတိယနှစ် (ဒု) ---
PASSED_SEATS |= make_range("ဒု-ဓ-", 1, 18, exclude=[2,7,8,])
PASSED_SEATS |= make_range("ဒု-ရပ-", 1, 41, exclude=[2,11,22,28,30,33,37,38,39])
PASSED_SEATS |= make_range("ဒု-သခ-", 1, 31, exclude=[12,13,22,24,28,29,30])
PASSED_SEATS |= make_range("ဒု-သတ-", 1, 2, exclude=[])
PASSED_SEATS |= make_range("ဒု-ရခ-", 1,1, exclude=[])

#--- တတိယနှစ် (တ) ---
PASSED_SEATS |= make_range("တ-ဓ-", 1, 14, exclude=[1,6])
PASSED_SEATS |= make_range("တ-ရပ-", 1, 39, exclude=[24,26,27,28,29,31,36])
PASSED_SEATS |= make_range("တ-သခ-", 1, 30, exclude=[14,25])
PASSED_SEATS |= make_range("တ-သတ-", 1,1, exclude=[])
PASSED_SEATS |= make_range("တ-ရခ-", 1, 5, exclude=[1])

#--- စတုတ္ထနှစ် (စ) ---
PASSED_SEATS |= make_range("စ-ဓ-", 1, 36, exclude=[16, 25], qualify=[2,7])
PASSED_SEATS |= make_range("စ-ရပ-", 1, 41, exclude=[3], qualify=[10,22,27,38])
PASSED_SEATS |= make_range("စ-သခ-", 1, 43, exclude=[2,33,42], qualify=[15])
PASSED_SEATS |= make_range("စ-သတ-", 1, 8, exclude=[7], qualify=[4])
PASSED_SEATS |= make_range("စ-ရခ-", 1, 6, exclude=[3,4])
PASSED_SEATS |= make_range("စ-ပ-", 1, 593, exclude=[1,25,45,57,69,86,137,188,189,230,237,252,285,295,298,318,367,372,412,458,474,475,490,498,500,502,526,539,550,563,565,571])
PASSED_SEATS |= make_range("စ-အ-", 1, 163, exclude=[23,25,47,67,70,103,104,143,153])
PASSED_SEATS |= make_range("စ-ဒ-", 1, 114, exclude=[67,75,89,100,102]),qualify=[52,76,87])


# ==========================================
# ဝန်ဆောင်မှုနှင့် ဆက်သွယ်ရန် ဘွဲ့လျှောက်လွှာတင်ရန်
# ==========================================
SERVICE_FOOTER = """
──────────────────────
📌 **Kaung Kaung Education Service**
အဝေးသင် ကျောင်းအပ်၊ ဘွဲ့လျှောက်လွှာတင်ရန် 
Admin Account - @KaungHtetKyaw959
 📞09253616440
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "မင်္ဂလာပါ။ အောင်စာရင်းစစ်ဆေးရန် ခုံအမှတ်အပြည့်အစုံကို ရိုက်ထည့်ပေးပါ။\n"
        "ဥပမာ - စ-ပ-၁(ync)"
        f"{SERVICE_FOOTER}"
    )


async def check_seat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    raw_input = update.message.text.strip()
    seat_key = normalize_seat(raw_input)

    if seat_key in QUALIFY_SEATS:
        reply = (
            f"🎉 ခုံအမှတ် `{raw_input}` - **အောင်မြင်ပါတယ် (Qualify ပါပါတယ်)**\n"
            f"{SERVICE_FOOTER}"
        )
    elif seat_key in PASSED_SEATS:
        reply = (
            f"✅ ခုံအမှတ် `{raw_input}` - **အောင်မြင်ပါတယ်**\n"
            f"{SERVICE_FOOTER}"
        )
    else:
        reply = (
            f"ℹ️ ခုံအမှတ် `{raw_input}` သည် ဤအောင်မြင်သူစာရင်းတွင် "
            f"ပါဝင်ခြင်း မရှိပါ (ခုံအမှတ် မှန်မမှန် စစ်ဆေးပါ)။\n"
            f"{SERVICE_FOOTER}"
        )

    await update.message.reply_text(reply, parse_mode="Markdown")


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_seat))

    print(f"Bot is running... Total passed seats: {len(PASSED_SEATS)}, Qualify: {len(QUALIFY_SEATS)}")
    app.run_polling()


if __name__ == "__main__":
    main()
