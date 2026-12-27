import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Railway Variables မှာ BOT_TOKEN ထည့်ထားရင် အဲဒါကို ယူသုံးမယ်၊ မရှိရင် နောက်က Token ကို သုံးမယ်
BOT_TOKEN = os.getenv("BOT_TOKEN", "9066349352:AAFA29qoIFJ_Yx-d98oDMLKs85sMFwNVgnI")

# အင်္ဂလိပ်ဂဏန်းမှ မြန်မာဂဏန်းသို့ ပြောင်းရန်
MM_DIGITS = str.maketrans("0123456789", "၀၁၂၃၄၅၆၇၈၉")


def to_mm_num(n: int) -> str:
    return str(n).translate(MM_DIGITS)


def normalize_seat(text: str) -> str:
    return text.strip().replace(" ", "").lower()


def make_range(
    prefix: str,
    start: int,
    end: int,
    exclude: list[int] | None = None,
    qualify: list[int] | None = None,
    suffix: str = "(ync)",
) -> tuple[set[str], set[str]]:
    excluded = set(exclude or [])
    qualified = set(qualify or [])
    passed_seats: set[str] = set()
    qualify_seats: set[str] = set()

    for n in range(start, end + 1):
        if n in excluded:
            continue
        seat_key = normalize_seat(f"{prefix}{to_mm_num(n)}{suffix}")
        if n in qualified:
            qualify_seats.add(seat_key)
        else:
            passed_seats.add(seat_key)

    return passed_seats, qualify_seats


def add_group(
    passed_target: set[str],
    qualify_target: set[str],
    prefix: str,
    start: int,
    end: int,
    exclude: list[int] | None = None,
    qualify: list[int] | None = None,
    suffix: str = "(ync)",
) -> None:
    p_set, q_set = make_range(prefix, start, end, exclude=exclude, qualify=qualify, suffix=suffix)
    passed_target |= p_set
    qualify_target |= q_set


# ==========================================
# နှစ်အလိုက် / မေဂျာအလိုက် ခုံနံပါတ်များ
# နှစ် - ပ (1st), ဒု (2nd), တ (3rd), စ (4th)
# မေဂျာ - ဓ (ဓာတုဗေဒ), ရပ (ရူပဗေဒ), သခ (သင်္ချာ), သတ (သတ္တဗေဒ), ရခ (ရုက္ခဗေဒ), ပ (ပထဝီဝင်), အ (အင်္ဂလိပ်စာ), ဒ (ဒဿနိကဗေဒ), မ (မြန်မာစာ), သ (သမိုင်း)
# ==========================================
PASSED_SEATS: set[str] = set()
QUALIFY_SEATS: set[str] = set()

# --- ပထမနှစ် (ပ) ---
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ပ-ဓ-", 1, 16, exclude=[1, 3, 8, 10, 11, 15])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ပ-ရပ-", 1, 23, exclude=[2, 3, 5, 8, 10, 12, 13, 14, 15, 16, 17])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ပ-သခ-", 1, 19, exclude=[2, 5, 6, 7, 9, 11, 13, 14, 15, 17])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ပ-သတ-", 1, 6, exclude=[4])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ပ-ရခ-", 1, 3, exclude=[1, 2])

# --- ဒုတိယနှစ် (ဒု) ---
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ဒု-ဓ-", 1, 18, exclude=[2, 7, 8])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ဒု-ရပ-", 1, 41, exclude=[2, 11, 22, 28, 30, 33, 37, 38, 39])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ဒု-သခ-", 1, 31, exclude=[12, 13, 22, 24, 28, 29, 30])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ဒု-သတ-", 1, 2, exclude=[])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "ဒု-ရခ-", 1, 10, exclude=[])  # နောက်ဆုံးဂဏန်း 10 ကို လိုအပ်သလို ပြင်ပါ

# --- တတိယနှစ် (တ) ---
# add_group(PASSED_SEATS, QUALIFY_SEATS, "တ-ဓ-", 1, 14, exclude=[1, 6])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "တ-ရပ-", 1, 39, exclude=[24, 26, 27, 28, 29, 31, 36])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "တ-သခ-", 1, 30, exclude=[14, 25])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "တ-သတ-", 1, 10, exclude=[])  # နောက်ဆုံးဂဏန်း 10 ကို လိုအပ်သလို ပြင်ပါ
# add_group(PASSED_SEATS, QUALIFY_SEATS, "တ-ရခ-", 1, 5, exclude=[1])

# --- စတုတ္ထနှစ် (စ) ---
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-ဓ-", 1, 36, exclude=[16, 25], qualify=[2, 7])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-ရပ-", 1, 41, exclude=[3], qualify=[10, 22, 27, 38])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-သခ-", 1, 43, exclude=[2, 33, 42], qualify=[15])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-သတ-", 1, 8, exclude=[7], qualify=[4])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-ရခ-", 1, 6, exclude=[3, 4])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-ပ-", 1, 593, exclude=[1, 25, 45, 57, 69, 86, 137, 188, 189, 230, 237, 252, 285, 295, 298, 318, 367, 372, 412, 458, 474, 475, 490, 498, 500, 502, 526, 539, 550, 563, 565, 571])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-အ-", 1, 163, exclude=[23, 25, 47, 67, 70, 103, 104, 143, 153])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-ဒ-", 1, 114, exclude=[67, 75, 89, 100, 102], qualify=[52, 76, 87])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-မ-", 1, 445, exclude=[5, 106, 187, 190, 245, 249, 271, 296, 297, 343, 347, 351, 370, 373, 377, 393, 405, 418, 425, 439, 445 ], qualify=[2, 27, 75, 80, 82, 83, 84, 88, 93, 104, 125, 128, 132, 149, 151, 157, 159, 160, 192, 206, 207, 235, 294, 302, 363, 416, 417])
# add_group(PASSED_SEATS, QUALIFY_SEATS, "စ-သ-", 1, 862, exclude=[50, 66, 77, 84, 87, 118, 126, 152, 166, 171, 179, 191, 228, ,243, 256, 309, 316, 328, 334, 337, 357, 367, 375, 386, 429, 442, 446, 474, 498, 502, 530, 532, 534, 559, 576, 585, 593, 598, 610, 621, 629, 647, 655, 665, 666, 667, 668, 680, 715, 717, 731, 733, 734, 736, 749, 759, 771, 783, 802, 807, 815, 835, 841, ,842, 843, 846, 847, 849, 857, 858, 859, 860], qualify=[73, 193, 222, 266, 267, 268,  358])


# ==========================================
# ဝန်ဆောင်မှုနှင့် ဆက်သွယ်ရန် လိပ်စာ
# ==========================================
SERVICE_FOOTER = """
──────────────────────
📌 **Kaung Kaung Education Service**
အဝေးသင် ကျောင်းအပ်၊ ဘွဲ့လျှောက်လွှာတင်ရန် 
@KaungHtetKyaw959
 📞09253616440
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "မင်္ဂလာပါ။ အောင်စာရင်းစစ်ဆေးရန် ခုံအမှတ်အပြည့်အစုံကို ရိုက်ထည့်ပေးပါ။\n"
        "ဥပမာ - စ-သ-၁(ync)"
        f"{SERVICE_FOOTER}",
        parse_mode="Markdown",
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

    print(f"Bot is running... Passed: {len(PASSED_SEATS)}, Qualify: {len(QUALIFY_SEATS)}")
    app.run_polling()


if __name__ == "__main__":
    main()
    
