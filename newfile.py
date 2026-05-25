from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = "7938307152:AAFpUrVfza5sSctU0kYG6yWeABvtKUiMJwI"

# Храним прошлое количество участников
old_members = {}

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    chat = await context.bot.get_chat(chat_id)

    members = await context.bot.get_chat_member_count(chat_id)

    # Получаем старое значение
    old_count = old_members.get(chat_id, members)

    growth = members - old_count

    # Обновляем значение
    old_members[chat_id] = members

    text = f"""
📊 Статистика канала

📛 Название: {chat.title}
👥 Участников: {members}
📈 Прирост: {growth}
🆔 ID: {chat.id}
"""

    await update.message.reply_text(text)

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("stats", stats))

print("Бот запущен")

app.run_polling()