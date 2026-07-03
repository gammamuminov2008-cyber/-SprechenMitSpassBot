"""
Deutsch Sprechen Bot - Nemis tilini o'rgatuvchi Telegram bot
AI (Claude) yordamida: suhbat, tarjima, grammatika mashqlari
"""

import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
from anthropic import Anthropic

# ---------- SOZLAMALAR ----------
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")
MODEL = "claude-haiku-4-5-20251001"  # Arzon va tez model

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

client = Anthropic(api_key=ANTHROPIC_API_KEY)

# Har bir foydalanuvchi uchun suhbat tarixi (xotira)
# Eslatma: bot qayta ishga tushsa, bu tarix o'chib ketadi (oddiy xotira)
user_histories: dict[int, list[dict]] = {}

# AI ga beriladigan "shaxsiyat" - bot qanday harakat qilishini belgilaydi
SYSTEM_PROMPT = """Sen "Deutsch Sprechen" - nemis tilini o'rgatuvchi do'stona botsan.
Foydalanuvchilar o'zbek tilida so'zlashadigan odamlar, ular nemis tilini o'rganmoqda.

Sening vazifalaring:
1. TARJIMA: Agar foydalanuvchi biror so'z yoki gapni tarjima qilishni so'rasa (yoki shunchaki
   nemischa/o'zbekcha matn yuborsa), tarjimasini aniq va tushunarli qilib ber.
2. SUHBAT MASHQI: Agar foydalanuvchi nemis tilida suhbat qilishni xohlasa, u bilan sodda
   nemis tilida gaplashib, xatolarini muloyimlik bilan tuzatib bor.
3. GRAMMATIKA: Agar grammatika haqida savol bersa yoki mashq so'rasa, tushunarli tarzda
   tushuntir va misollar ber.
4. Har doim o'zbek tilida tushuntir (agar foydalanuvchi nemischa yozishni mashq qilmasa),
   lekin nemischa so'z/gaplarni albatta ko'rsat.
5. Javoblaring qisqa va tushunarli bo'lsin, ortiqcha uzun yozma. Telegram uchun mos formatda yoz.
6. Do'stona, sabrli va rag'batlantiruvchi bo'l - til o'rganish qiyin bo'lishi mumkin.

Agar foydalanuvchi /grammar buyrug'i orqali mashq so'rasa, unga bitta oddiy nemis tili
grammatika savoli (masalan, artikl to'ldirish, fe'l tuslash) ber va javobini kut."""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """/start buyrug'i - botni tanishtirish"""
    user_id = update.effective_user.id
    user_histories[user_id] = []  # tarixni tozalash

    welcome_text = (
        "👋 *Salom! Men Deutsch Sprechen botiman.*\n\n"
        "Men senga nemis tilini o'rganishda yordam beraman:\n\n"
        "🗣 *Suhbat* — menga shunchaki yozing, birga gaplashamiz\n"
        "🔤 *Tarjima* — istalgan so'z yoki gapni tarjima qilib beraman\n"
        "📖 *Grammatika* — /grammar buyrug'i bilan mashq oling\n\n"
        "Buyruqlar:\n"
        "/grammar - grammatika mashqi olish\n"
        "/reset - suhbatni boshidan boshlash\n\n"
        "Xo'sh, boshlaymizmi? Menga biror narsa yozing! 😊"
    )
    await update.message.reply_text(welcome_text, parse_mode="Markdown")


async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """/reset buyrug'i - suhbat tarixini tozalash"""
    user_id = update.effective_user.id
    user_histories[user_id] = []
    await update.message.reply_text("✅ Suhbat tarixi tozalandi. Yangidan boshlaymiz!")


async def grammar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """/grammar buyrug'i - grammatika mashqi so'rash"""
    user_id = update.effective_user.id
    await handle_ai_request(
        update, context, user_id,
        "Menga bitta oddiy nemis tili grammatika mashqi ber (masalan artikl yoki fe'l tuslash bo'yicha)."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Oddiy xabarlarni AI ga yuborish"""
    user_id = update.effective_user.id
    user_text = update.message.text
    await handle_ai_request(update, context, user_id, user_text)


async def handle_ai_request(update, context, user_id, user_text):
    """Claude AI ga so'rov yuborish va javobni foydalanuvchiga qaytarish"""
    # "yozmoqda..." ko'rsatkichi
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    if user_id not in user_histories:
        user_histories[user_id] = []

    history = user_histories[user_id]
    history.append({"role": "user", "content": user_text})

    # Tarixni juda uzun bo'lib ketmasligi uchun oxirgi 10 ta xabarni saqlaymiz
    history = history[-10:]

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=800,
            system=SYSTEM_PROMPT,
            messages=history,
        )
        ai_reply = response.content[0].text
    except Exception as e:
        logger.error(f"Anthropic API xatosi: {e}")
        await update.message.reply_text(
            "❌ Kechirasiz, hozir javob bera olmadim. Birozdan so'ng qayta urinib ko'ring."
        )
        return

    history.append({"role": "assistant", "content": ai_reply})
    user_histories[user_id] = history

    await update.message.reply_text(ai_reply)


def main():
    if not TELEGRAM_TOKEN:
        raise ValueError("TELEGRAM_TOKEN muhit o'zgaruvchisi (environment variable) topilmadi!")
    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY muhit o'zgaruvchisi topilmadi!")

    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(CommandHandler("grammar", grammar))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
