
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import Application,CommandHandler,CallbackQueryHandler,MessageHandler,ContextTypes,filters
from config import *
async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
 kb=InlineKeyboardMarkup([[InlineKeyboardButton("💳 تم التحويل",callback_data="deposit")]])
 await update.message.reply_text(f"أهلاً بك في {SITE_NAME}\nرقم أورنج: {ORANGE_NUMBER}",reply_markup=kb)
async def deposit(update,context):
 q=update.callback_query; await q.answer(); context.user_data["wait_amount"]=True; await q.message.reply_text("اكتب مبلغ التحويل")
async def txt(update,context):
 if context.user_data.get("wait_amount"):
  context.user_data["amount"]=update.message.text; context.user_data["wait_amount"]=False; context.user_data["wait_photo"]=True; await update.message.reply_text("ارسل صورة التحويل")
async def photo(update,context):
 if not context.user_data.get("wait_photo"): return
 context.user_data["wait_photo"]=False
 p=update.message.photo[-1].file_id
 u=update.effective_user
 await context.bot.send_photo(chat_id=ADMIN_ID,photo=p,caption=f"طلب جديد\n{u.full_name}\nID:{u.id}\nالمبلغ:{context.user_data['amount']}")
 await update.message.reply_text("تم إرسال طلبك.")
app=Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CallbackQueryHandler(deposit,pattern="deposit"))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,txt))
app.add_handler(MessageHandler(filters.PHOTO,photo))
if __name__ == "__main__":
    app.run_polling()
