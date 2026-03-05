from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

TOKEN = "8738867285:AAFmv5q8BngW41mmYuBMB3V3QtqlEt-ydj8"
OWNER_ID = 5442526439

waiting_replies = {}

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("رد", callback_data=f"reply_{user.id}")]
    ])

    msg = f"📩 رسالة جديدة\n\n👤 {user.full_name}\n🆔 {user.id}\n\n💬 {text}"
    await context.bot.send_message(chat_id=OWNER_ID, text=msg, reply_markup=keyboard)

async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if update.effective_user.id != OWNER_ID:
        return

    user_id = int(query.data.split("_")[1])
    waiting_replies[OWNER_ID] = user_id

    await query.message.reply_text("✍️ اكتب الرد الآن...")

async def send_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == OWNER_ID and OWNER_ID in waiting_replies:
        user_id = waiting_replies.pop(OWNER_ID)
        await context.bot.send_message(chat_id=user_id, text=update.message.text)
        await update.message.reply_text("✅ تم إرسال الرد")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_message))
app.add_handler(CallbackQueryHandler(handle_button))
app.add_handler(MessageHandler(filters.TEXT & filters.User(OWNER_ID), send_reply))

app.run_polling()
