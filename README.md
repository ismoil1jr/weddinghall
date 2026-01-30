# Grand Saxovat Restaurant - Django Loyiha

## 📁 Loyiha Strukturasi

```
grand_saxovat/
├── manage.py
├── grand_saxovat/          # Asosiy project papkasi
│   ├── __init__.py
│   ├── settings.py         # saxovat_settings.py dan oling
│   ├── urls.py             # Asosiy URL lar
│   └── wsgi.py
├── saxovat/                # App papkasi
│   ├── __init__.py
│   ├── views.py            # saxovat_views.py
│   ├── urls.py             # saxovat_urls.py
│   └── apps.py
├── templates/
│   └── index.html          # saxovat_index.html
├── static/
│   └── images/
│       └── logo.png        # Logo rasm
├── logs/
│   └── saxovat.log
└── requirements.txt
```

## 🚀 O'rnatish

### 1. Virtual environment yaratish
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 2. Kutubxonalarni o'rnatish
```bash
pip install django requests
```

### 3. Django loyiha yaratish
```bash
django-admin startproject grand_saxovat
cd grand_saxovat
python manage.py startapp saxovat
```

### 4. Fayllarni joylashtirish
- `saxovat_views.py` → `saxovat/views.py`
- `saxovat_urls.py` → `saxovat/urls.py`
- `saxovat_index.html` → `templates/index.html`
- `saxovat_settings.py` → `grand_saxovat/settings.py` ga qo'shing

### 5. Telegram Bot Token olish

1. Telegram da @BotFather ga yozing
2. `/newbot` buyrug'ini yuboring
3. Bot nomini va username ni kiriting
4. Token ni oling va `views.py` da yozing:
```python
TELEGRAM_BOT_TOKEN = 'YOUR_BOT_TOKEN'
```

5. Chat ID olish uchun @userinfobot ga yozing
```python
TELEGRAM_CHAT_ID = 'YOUR_CHAT_ID'
```

### 6. Asosiy urls.py ni sozlash
```python
# grand_saxovat/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('saxovat.urls')),
]
```

### 7. settings.py ga qo'shish
```python
INSTALLED_APPS = [
    ...
    'saxovat',
]

TEMPLATES = [
    {
        'DIRS': [BASE_DIR / 'templates'],
        ...
    },
]
```

### 8. logs papkasini yaratish
```bash
mkdir logs
```

### 9. Serverni ishga tushirish
```bash
python manage.py runserver
```

## 📱 Telegram Xabar Formati

Bron qilinganda Telegram chatga shunday xabar keladi:

```
🎊 YANGI BRON SO'ROVI! 🎊

━━━━━━━━━━━━━━━━━━━━━

👤 Mijoz: Abdulloh Karimov
📱 Telefon: +998 90 123 45 67

━━━━━━━━━━━━━━━━━━━━━

📅 Sana: 15.03.2025
👥 Mehmonlar: 150 kishi
🏛 Zal: O'rta Zal (100-200 kishi)
🎉 Marosim: To'y marosimi 💒

━━━━━━━━━━━━━━━━━━━━━

💬 Qo'shimcha:
Premium bezak kerak

━━━━━━━━━━━━━━━━━━━━━

🕐 Yuborilgan vaqt: 24.01.2025 15:30:45
🌐 IP: 192.168.1.1

━━━━━━━━━━━━━━━━━━━━━
Grand Saxovat Restaurant
🌐 grandsaxovat.uz
```

## 🔧 Production uchun

### Nginx + Gunicorn sozlash
```bash
pip install gunicorn
gunicorn grand_saxovat.wsgi:application --bind 0.0.0.0:8000
```

### settings.py (Production)
```python
DEBUG = False
ALLOWED_HOSTS = ['grandsaxovat.uz', 'www.grandsaxovat.uz']
CSRF_TRUSTED_ORIGINS = ['https://grandsaxovat.uz']
```

## 📞 Yordam

Savollar bo'lsa murojaat qiling!