# bot.py
import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# === EI JAYGA TE TOMAR GROUP ID BOSHAO ===
# Example: -1001234567890 (always minus diye start)
FORWARD_CHAT_ID = int(os.getenv("FORWARD_CHAT_ID", " -1003344572076"))
# =========================================


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = (
        f"👋 Hello {user.first_name}!\n\n"
        "This bot will forward your messages to the admin group ✅"
    )
    await update.message.reply_text(text)


# main forward handler
async def forward_to_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message

    # Sudhu private chat theke forward korte chaile:
    if message.chat.type != "private":
        return

    try:
        # message group e forward
        await context.bot.forward_message(
            chat_id=FORWARD_CHAT_ID,
            from_chat_id=message.chat.id,
            message_id=message.message_id,
        )

        # ইচ্ছা করলে user ke confirm dite paro:
        # await message.reply_text("✅ Your message has been sent to the admin.")
    except Exception as e:
        logger.error(f"Forward error: {e}")


async def main():
    # BOT TOKEN
    token = os.getenv("BOT_TOKEN", "8454861751:AAHN7MC-5NsFB4fQ3eVcoTvrDKl-wmqWNsA")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))

    # sob text, photo, etc. forward korbo
    app.add_handler(
        MessageHandler(
            filters.ALL & ~filters.COMMAND,   # /start, /help বাদ
            forward_to_group,
        )
    )

    logger.info("Bot is starting...")
    await app.run_polling()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
