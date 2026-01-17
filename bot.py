import os
import random
from datetime import datetime
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler

# .env fayldan o'qish
load_dotenv()

# States
SELECTING_ACTION, SELECTING_STADION, ENTERING_NAME, ENTERING_DATE, ENTERING_TIME, SEARCHING_BOOKING, CANCELING_BOOKING, CHECKING_AVAILABLE, ENTERING_CHECK_DATE = range(9)

class StadionBot:
    def __init__(self):
        self.stadionlar = {
            "1": {"nom": "Bunyodkor Stadioni", "sigim": 34000, "joylashuv": "Toshkent"},
            "2": {"nom": "Milliy Stadion", "sigim": 25000, "joylashuv": "Toshkent"},
            "3": {"nom": "JAR Stadioni", "sigim": 11500, "joylashuv": "Toshkent"},
            "4": {"nom": "Paxtakor Stadioni", "sigim": 35000, "joylashuv": "Toshkent"},
            "5": {"nom": "Markaziy Stadion", "sigim": 28000, "joylashuv": "Samarqand"}
        }
        self.bron_qilingan = {}
    
    def stadionlarni_korsat(self):
        result = "🏟 *MAVJUD STADIONLAR*\n" + "="*50 + "\n\n"
        for key, stadion in self.stadionlar.items():
            result += f"{key}. {stadion['nom']}\n"
            result += f"   👥 Sig'im: {stadion['sigim']:,} kishi\n"
            result += f"   📍 Joylashuv: {stadion['joylashuv']}\n"
            result += "-"*50 + "\n"
        return result
    
    def stadion_bron_qilish(self, stadion_id, ism, sana, soat):
        if stadion_id not in self.stadionlar:
            return "❌ Bunday stadion mavjud emas!"
        
        bron_kod = f"BRON{random.randint(1000, 9999)}"
        self.bron_qilingan[bron_kod] = {
            "stadion": self.stadionlar[stadion_id]['nom'],
            "mijoz": ism,
            "sana": sana,
            "soat": soat,
            "bron_vaqti": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        return f"""✅ *BRON MUVAFFAQIYATLI YARATILDI*

🎫 Bron kodi: `{bron_kod}`
🏟 Stadion: {self.stadionlar[stadion_id]['nom']}
👤 Mijoz: {ism}
📅 Sana: {sana}
⏰ Soat: {soat}
🕐 Bron vaqti: {self.bron_qilingan[bron_kod]['bron_vaqti']}

⚠️ Bu kodni saqlang! Bekor qilish uchun kerak bo'ladi."""
    
    def bron_qidirish(self, bron_kod):
        if bron_kod in self.bron_qilingan:
            bron = self.bron_qilingan[bron_kod]
            return f"""🔍 *BRON TOPILDI*

🎫 Kod: `{bron_kod}`
🏟 Stadion: {bron['stadion']}
👤 Mijoz: {bron['mijoz']}
📅 Sana: {bron['sana']}
⏰ Soat: {bron['soat']}
🕐 Bron qilingan: {bron['bron_vaqti']}"""
        return "❌ Bunday bron topilmadi!"
    
    def bron_bekor_qilish(self, bron_kod):
        if bron_kod in self.bron_qilingan:
            del self.bron_qilingan[bron_kod]
            return "✅ Bron muvaffaqiyatli bekor qilindi!"
        return "❌ Bunday bron topilmadi!"
    
    def bosh_vaqtlarni_tekshirish(self, stadion_id, sana):
        if stadion_id not in self.stadionlar:
            return "❌ Bunday stadion mavjud emas!"
        
        # O'sha stadion va sanada band qilingan soatlarni topish
        band_soatlar = []
        for bron in self.bron_qilingan.values():
            if (bron['stadion'] == self.stadionlar[stadion_id]['nom'] and 
                bron['sana'] == sana):
                band_soatlar.append(bron['soat'])
        
        # Barcha mumkin bo'lgan soatlar (08:00 dan 22:00 gacha)
        barcha_soatlar = [f"{h:02d}:00" for h in range(8, 23)]
        
        # Bo'sh soatlarni topish
        bosh_soatlar = [s for s in barcha_soatlar if s not in band_soatlar]
        
        result = f"🏟 *{self.stadionlar[stadion_id]['nom']}*\n"
        result += f"📅 Sana: {sana}\n\n"
        
        if band_soatlar:
            result += "🔴 *Band soatlar:*\n"
            for soat in sorted(band_soatlar):
                result += f"   ❌ {soat}\n"
            result += "\n"
        
        if bosh_soatlar:
            result += "🟢 *Bo'sh soatlar:*\n"
            for soat in bosh_soatlar:
                result += f"   ✅ {soat}\n"
        else:
            result += "❌ Bu kunda hamma soatlar band!\n"
        
        return result

# Global bot instance
bot = StadionBot()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    
    # Username yoki ism olish
    if user.username:
        greeting = f"@{user.username}"
    elif user.first_name:
        greeting = user.first_name
    else:
        greeting = "mehmon"
    
    keyboard = [
        ["🏟 Stadionlar", "📝 Bron qilish"],
        ["🔍 Bronni qidirish", "❌ Bekor qilish"],
        ["📅 Bo'sh vaqtlar"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        f"👋 Assalomu aleykum, *{greeting}*!\n\n"
        "🏟 *STADION BRON QILISH BOTIGA XUSH KELIBSIZ!*\n\n"
        "Kerakli bo'limni tanlang:",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )
    return SELECTING_ACTION

async def handle_action(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    if text == "🏟 Stadionlar":
        result = bot.stadionlarni_korsat()
        await update.message.reply_text(result, parse_mode='Markdown')
        return SELECTING_ACTION
    
    elif text == "📝 Bron qilish":
        result = bot.stadionlarni_korsat()
        await update.message.reply_text(
            result + "\n\n📝 Stadion raqamini kiriting (1-5):",
            parse_mode='Markdown'
        )
        return SELECTING_STADION
    
    elif text == "🔍 Bronni qidirish":
        await update.message.reply_text("🔍 Bron kodini kiriting:")
        return SEARCHING_BOOKING
    
    elif text == "❌ Bekor qilish":
        await update.message.reply_text("❌ Bekor qilish uchun bron kodini kiriting:")
        return CANCELING_BOOKING
    
    elif text == "📅 Bo'sh vaqtlar":
        result = bot.stadionlarni_korsat()
        await update.message.reply_text(
            result + "\n\n📝 Stadion raqamini kiriting (1-5):",
            parse_mode='Markdown'
        )
        return CHECKING_AVAILABLE
    
    return SELECTING_ACTION

async def handle_stadion_selection(update: Update, context: ContextTypes.DEFAULT_TYPE):
    stadion_id = update.message.text
    
    if stadion_id not in bot.stadionlar:
        await update.message.reply_text("❌ Noto'g'ri raqam! 1-5 orasida tanlang:")
        return SELECTING_STADION
    
    context.user_data['stadion_id'] = stadion_id
    await update.message.reply_text("👤 Ismingizni kiriting:")
    return ENTERING_NAME

async def handle_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['ism'] = update.message.text
    await update.message.reply_text("📅 Sanani kiriting (masalan: 2026-01-25):")
    return ENTERING_DATE

async def handle_date(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['sana'] = update.message.text
    await update.message.reply_text("⏰ Soatni kiriting (masalan: 14:00):")
    return ENTERING_TIME

async def handle_time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    soat = update.message.text
    
    result = bot.stadion_bron_qilish(
        context.user_data['stadion_id'],
        context.user_data['ism'],
        context.user_data['sana'],
        soat
    )
    
    await update.message.reply_text(result, parse_mode='Markdown')
    return SELECTING_ACTION

async def handle_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kod = update.message.text
    result = bot.bron_qidirish(kod)
    await update.message.reply_text(result, parse_mode='Markdown')
    return SELECTING_ACTION

async def handle_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kod = update.message.text
    result = bot.bron_bekor_qilish(kod)
    await update.message.reply_text(result, parse_mode='Markdown')
    return SELECTING_ACTION

async def handle_check_stadion(update: Update, context: ContextTypes.DEFAULT_TYPE):
    stadion_id = update.message.text
    
    if stadion_id not in bot.stadionlar:
        await update.message.reply_text("❌ Noto'g'ri raqam! 1-5 orasida tanlang:")
        return CHECKING_AVAILABLE
    
    context.user_data['check_stadion_id'] = stadion_id
    await update.message.reply_text("📅 Sanani kiriting (masalan: 2026-01-25):")
    return ENTERING_CHECK_DATE

async def handle_check_date(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sana = update.message.text
    stadion_id = context.user_data['check_stadion_id']
    
    result = bot.bosh_vaqtlarni_tekshirish(stadion_id, sana)
    await update.message.reply_text(result, parse_mode='Markdown')
    return SELECTING_ACTION

def main():
    # .env fayldan token o'qish
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    
    if not BOT_TOKEN:
        print("❌ XATO: BOT_TOKEN topilmadi!")
        print("📝 .env faylini yarating va BOT_TOKEN qo'shing")
        return
    
    application = Application.builder().token(BOT_TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            SELECTING_ACTION: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_action)],
            SELECTING_STADION: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_stadion_selection)],
            ENTERING_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_name)],
            ENTERING_DATE: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_date)],
            ENTERING_TIME: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_time)],
            SEARCHING_BOOKING: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_search)],
            CANCELING_BOOKING: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_cancel)],
            CHECKING_AVAILABLE: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_check_stadion)],
            ENTERING_CHECK_DATE: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_check_date)],
        },
        fallbacks=[CommandHandler("start", start)],
    )
    
    application.add_handler(conv_handler)
    
    print("🤖 Bot ishga tushdi...")
    application.run_polling()

if __name__ == "__main__":
    main()