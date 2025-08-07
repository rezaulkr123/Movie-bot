from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import firebase_admin
from firebase_admin import credentials, db

# Firebase সেটআপ
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://file-store-bot-fd9a8-default-rtdb.firebaseio.com/'
})

# বট টোকেন (আপনার টোকেন দিয়ে প্রতিস্থাপন করুন)
TOKEN = "8087026338:AAGlHyx1IbUgZuOWL2ifxclOdBvW1806_WA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎥 **ভিডিও বটে স্বাগতম!**\n\n"
        "একটি **ভিডিও কোড** সেন্ড করুন (যেমন: ABC123)"
    )

async def handle_code(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_code = update.message.text.strip().upper()
    
    try:
        # Firebase থেকে ডাটা পড়ুন
        video_ref = db.reference(f'videos/{user_code}')
        video_data = video_ref.get()
        
        if video_data:
            await update.message.reply_text(
                f"🎬 **ভিডিও কোড:** {user_code}\n\n"
                f"📝 **বর্ণনা:** {video_data.get('description', 'N/A')}\n\n"
                f"🔗 **ডাউনলোড লিংক:** {video_data['download_link']}"
            )
        else:
            await update.message.reply_text("❌ এই কোডে কোনো ভিডিও খুঁজে পাওয়া যায়নি!")
            
    except Exception as e:
        await update.message.reply_text("⚠️ সিস্টেমে সমস্যা হচ্ছে। পরে আবার চেষ্টা করুন")

if __name__ == "__main__":
    print("বট চালু হচ্ছে...")
    app = Application.builder().token(TOKEN).build()
    
    # কমান্ড হ্যান্ডলার
    app.add_handler(CommandHandler("start", start))
    
    # মেসেজ হ্যান্ডলার
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_code))
    
    print("বট একটিভ...")
    app.run_polling()
