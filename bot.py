import os
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# យក Token ដែល BotFather ឱ្យមកដាក់ទីនេះ
TOKEN = "8936788398:AAGJqxZNpPQFwgpdfD3waRMXcVrsV7kefPA"

# លោក ID របស់ Telegram Group គោលដៅដែលអ្នកបានផ្ដល់ឱ្យ
SIEM_REAP_CHAT_ID = "-1004452245696"
PHNOM_PENH_CHAT_ID = "-1003987745232"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    text = message.text or message.caption
    
    if not text:
        return

    # ពិនិត្យលក្ខខណ្ឌខេត្តសៀមរាប
    if "សៀមរាប" in text or "Siem Reap" in text:
        await context.bot.forward_message(
            chat_id=SIEM_REAP_CHAT_ID,
            from_chat_id=message.chat_id,
            message_id=message.message_id
        )
    
    # ពិនិត្យលក្ខខណ្ឌរាជធានីភ្នំពេញ
    elif "ភ្នំពេញ" in text or "Phnom Penh" in text:
        await context.bot.forward_message(
            chat_id=PHNOM_PENH_CHAT_ID,
            from_chat_id=message.chat_id,
            message_id=message.message_id
        )

def main():
    # បង្កើត Application របស់ Bot
    app = ApplicationBuilder().token(TOKEN).build()
    
    # ចាប់យកគ្រប់សារអត្ថបទទាំងអស់ដែលផ្ញើចូល Bot (លើកលែងតែ Command ដូចជា /start)
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    
    print("Bot កំពុងដំណើរការ...")
    # ដំណើរការ Bot ឱ្យរង់ចាំទិន្នន័យចូលមកជានិច្ច
    app.run_polling()

if __name__ == "__main__":
    main()

