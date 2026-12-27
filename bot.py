async def check_seat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"⏳ အောင်စာရင်းကို လောလောဆယ် ထုတ်ပြန်ခြင်း မရှိသေးပါ။\n"
        f"{SERVICE_FOOTER}",
        parse_mode="Markdown",
    )
    
