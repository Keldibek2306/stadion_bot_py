# 🏟 Stadion Bron Qilish Bot

Telegram orqali stadionlarni bron qilish uchun bot.

## ✨ Imkoniyatlar

- 🏟 Stadionlar ro'yxatini ko'rish
- 📝 Stadion bron qilish
- 📅 Bo'sh vaqtlarni tekshirish
- 🔍 Bronni qidirish
- ❌ Bronni bekor qilish

## 📋 O'rnatish

### 1. Repository'ni klonlash

```bash
git clone https://github.com/sizning-username/stadion-bot.git
cd stadion-bot
```

### 2. Virtual environment yaratish

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows
```

### 3. Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4. Bot yaratish

1. Telegram'da [@BotFather](https://t.me/BotFather) ga boring
2. `/newbot` buyrug'ini yuboring
3. Bot nomini kiriting
4. Username kiriting
5. Token oling

### 5. .env fayl yaratish

`.env.example` ni `.env` ga nusxalang:

```bash
cp .env.example .env
```

`.env` faylini tahrirlang va tokenni kiriting:

```env
BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
```

### 6. Botni ishga tushirish

```bash
python bot.py
```

## 🎯 Foydalanish

1. Telegram'da botingizni toping
2. `/start` buyrug'ini yuboring
3. Kerakli tugmani tanlang:
   - **🏟 Stadionlar** - barcha stadionlarni ko'rish
   - **📝 Bron qilish** - yangi bron yaratish
   - **📅 Bo'sh vaqtlar** - qaysi soat bo'sh ekanligini bilish
   - **🔍 Bronni qidirish** - bron haqida ma'lumot olish
   - **❌ Bekor qilish** - bronni bekor qilish

## 📁 Fayl tuzilmasi

```
stadion-bot/
├── bot.py              # Asosiy bot kodi
├── requirements.txt    # Python kutubxonalari
├── .env.example        # .env namunasi
├── .env               # Token (git'ga yuklanmaydi)
├── .gitignore         # Git ignore fayli
└── README.md          # Bu fayl
```

## 🔒 Xavfsizlik

- ⚠️ `.env` faylini **hech qachon** GitHub'ga yuklamang!
- ✅ `.gitignore` da `.env` borligiga ishonch hosil qiling
- ✅ Tokenni boshqalar bilan ulashmang

## 🤝 Hissa qo'shish

Pull request'lar qabul qilinadi!

## 📝 Litsenziya

MIT License

## 👤 Muallif

Keldibek Shamsiyev