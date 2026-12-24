# KhodashBot

یک ربات ساده تلگرام در پایتون، بدون نیاز به بسته‌های جانبی.

## پیش‌نیازها

- Python 3.10 یا جدیدتر

## راه‌اندازی

ابتدا توکن ربات تلگرام را به‌دست آورید، سپس:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 bot.py
```

توکن را در متغیر محیطی تنظیم کنید:

```bash
export KHODASH_BOT_TOKEN="توکن-ربات"
python3 bot.py
```

## دستورات

- `/start` - شروع گفتگو
- `/help` - راهنمای دستورات
- `/about` - درباره ربات
- `/echo متن` - تکرار متن
- `/time` - نمایش ساعت فعلی به وقت UTC
- `/id` - نمایش شناسهٔ گفتگو
- `/roll` - انداختن تاس مجازی

## تست

```bash
python3 -m unittest -v
```
