# Deutsch Sprechen Bot — O'rnatish Qo'llanmasi

Bu qo'llanma sizga botni noldan ishga tushirishda yordam beradi. Har bir qadamni ketma-ket bajaring.

---

## 1-QADAM: Telegram Bot Tokenini olish

1. Telegram'da **@BotFather** ni toping va suhbat oching
2. `/newbot` buyrug'ini yuboring
3. Botga nom bering (masalan: "Deutsch Sprechen")
4. Botga username bering — u albatta `bot` bilan tugashi kerak (masalan: `deutsch_sprechen_uz_bot`)
5. BotFather sizga uzun bir **token** beradi, masalan:
   `7123456789:AAHdqTcvCH1vGWJxfSeofSAs0K5PALDsaw`
6. **Bu tokenni saqlab qo'ying** — hech kimga bermang!

## 2-QADAM: Anthropic API kalitini olish

1. https://console.anthropic.com saytiga kiring, ro'yxatdan o'ting
2. Chap menyudan **"API Keys"** bo'limiga o'ting
3. **"Create Key"** tugmasini bosing, kalitga nom bering
4. Chiqqan kalitni nusxalab oling (masalan: `sk-ant-api03-...`) — u faqat bir marta ko'rsatiladi!
5. **Billing** bo'limida karta qo'shib, biroz mablag' (masalan $5) qo'shib qo'ying

## 3-QADAM: Kodni sozlash

1. `.env.example` faylini nusxalab, nomini `.env` ga o'zgartiring
2. `.env` faylini oching va o'z tokenlaringizni yozing:
   ```
   TELEGRAM_TOKEN=sizning_botfather_tokeningiz
   ANTHROPIC_API_KEY=sizning_anthropic_kalitingiz
   ```

## 4-QADAM: Botni ishga tushirish

### A) Kompyuteringizda sinab ko'rish (ixtiyoriy)

Agar Python o'rnatilgan bo'lsa:
```bash
pip install -r requirements.txt
python bot.py
```
Telegram'da botingizga `/start` yozing — javob bersa, hammasi ishlayapti!

### B) Doimiy ishlashi uchun — Railway'ga joylash (tavsiya etiladi)

Railway — bepul va oson bulut xizmati, kompyuteringiz o'chsa ham bot ishlayveradi.

1. https://railway.app saytiga kiring, GitHub orqali ro'yxatdan o'ting
2. Avval bu loyihani **GitHub'ga yuklang**:
   - https://github.com da yangi repository yarating (masalan `deutsch-bot`)
   - Shu papkadagi barcha fayllarni (bot.py, requirements.txt, Procfile) o'sha repoga yuklang
3. Railway'da **"New Project" → "Deploy from GitHub repo"** ni tanlang
4. O'zingizning `deutsch-bot` repongizni tanlang
5. Railway loyihangiz sozlamalarida **"Variables"** bo'limiga o'ting va ikkita o'zgaruvchi qo'shing:
   - `TELEGRAM_TOKEN` = sizning tokeningiz
   - `ANTHROPIC_API_KEY` = sizning kalitingiz
6. Railway avtomatik ravishda botni ishga tushiradi. Bir necha daqiqadan so'ng botingiz 24/7 ishlaydi!

---

## Bot nima qila oladi?

- **Erkin suhbat** — botga istalgan tilda yozing, u nemis tilida gaplashadi, tuzatadi
- **Tarjima** — "bu so'zni tarjima qil: ..." deb yozsangiz bo'ldi
- **Grammatika mashqlari** — `/grammar` buyrug'i bilan
- **Suhbatni tozalash** — `/reset` buyrug'i bilan

## Muammo chiqsa

- Bot javob bermasa → tokenlar to'g'ri yozilganligini tekshiring
- "ANTHROPIC_API_KEY topilmadi" xatosi → `.env` fayl nomini to'g'ri qo'yganingizni tekshiring
- Boshqa xatolar bo'lsa — xato matnini menga yuboring, birga hal qilamiz
