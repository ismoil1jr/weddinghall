"""
Grand Saxovat Restaurant - Django Views
Telegram Bot Integratsiyasi bilan
"""

import json
import requests
import logging
from datetime import datetime
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_protect

logger = logging.getLogger(__name__)


# ============================================
# TELEGRAM BOT SOZLAMALARI - O'ZGARTIRING!
# ============================================
TELEGRAM_BOT_TOKEN = '8069929111:AAGINrlqu_iyUIAJFkkp8e481M14OZ6Hg2s'  # @BotFather dan oling
TELEGRAM_CHAT_ID = '5690099705'       # @userinfobot dan oling


# ============================================
# ZAL NOMLARI
# ============================================
HALL_NAMES = {
    'small': 'Kichik Zal (50-100 kishi)',
    'medium': "O'rta Zal (100-200 kishi)",
    'large': 'Katta Zal (200-400 kishi)',
}

EVENT_TYPES = {
    'wedding': "To'y marosimi 💒",
    'engagement': 'Unashtiruv 💍',
    'sunnat': "Sunnat to'yi 👶",
    'birthday': "Tug'ilgan kun 🎂",
    'corporate': 'Korporativ 🏢',
    'other': 'Boshqa',
}


# ============================================
# TELEGRAM XABAR YUBORISH
# ============================================
def send_telegram_message(message):
    """Telegramga xabar yuborish"""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    
    payload = {
        'chat_id': TELEGRAM_CHAT_ID,
        'text': message,
        'parse_mode': 'HTML'
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        result = response.json()
        
        if result.get('ok'):
            logger.info("Telegram xabar muvaffaqiyatli yuborildi")
            return True
        else:
            logger.error(f"Telegram xato: {result}")
            return False
            
    except requests.exceptions.Timeout:
        logger.error("Telegram so'rov vaqti tugadi")
        return False
    except Exception as e:
        logger.error(f"Telegram xato: {e}")
        return False


# ============================================
# BOSH SAHIFA
# ============================================
def home(request):
    """Bosh sahifa - Landing Page"""
    return render(request, 'index.html')


# ============================================
# BRON QILISH (POST)
# ============================================
@csrf_protect
@require_http_methods(["POST"])
def submit_booking(request):
    """Bron so'rovini qabul qilish va Telegramga yuborish"""
    try:
        # Form ma'lumotlarini olish
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        date = request.POST.get('date', '').strip()
        guests = request.POST.get('guests', '').strip()
        hall = request.POST.get('hall', '').strip()
        event_type = request.POST.get('event_type', '').strip()
        message = request.POST.get('message', '').strip()
        
        # Validatsiya
        errors = []
        if not name:
            errors.append('Ism kiritilmagan')
        if not phone:
            errors.append('Telefon raqam kiritilmagan')
        if not date:
            errors.append('Sana tanlanmagan')
        if not guests:
            errors.append('Mehmonlar soni kiritilmagan')
        if not hall:
            errors.append('Zal tanlanmagan')
        if not event_type:
            errors.append('Marosim turi tanlanmagan')
            
        if errors:
            return JsonResponse({
                'success': False,
                'message': ', '.join(errors)
            }, status=400)
        
        # Telefon formatlash
        phone_formatted = format_phone(phone)
        
        # Sana formatlash
        try:
            date_obj = datetime.strptime(date, '%Y-%m-%d')
            date_formatted = date_obj.strftime('%d.%m.%Y')
        except:
            date_formatted = date
        
        # Zal va marosim turi
        hall_name = HALL_NAMES.get(hall, hall)
        event_name = EVENT_TYPES.get(event_type, event_type)
        
        # Qo'shimcha ma'lumotlar
        timestamp = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        ip_address = get_client_ip(request)
        
        # Telegram xabar matni
        telegram_message = f"""
🎊 <b>YANGI BRON SO'ROVI!</b> 🎊

━━━━━━━━━━━━━━━━━━━━━

👤 <b>Mijoz:</b> {escape_html(name)}
📱 <b>Telefon:</b> <code>{phone_formatted}</code>

━━━━━━━━━━━━━━━━━━━━━

📅 <b>Sana:</b> {date_formatted}
👥 <b>Mehmonlar:</b> {guests} kishi
🏛 <b>Zal:</b> {hall_name}
🎉 <b>Marosim:</b> {event_name}

━━━━━━━━━━━━━━━━━━━━━
"""
        
        # Qo'shimcha xabar bo'lsa
        if message:
            telegram_message += f"""
💬 <b>Qo'shimcha:</b>
<i>{escape_html(message)}</i>

━━━━━━━━━━━━━━━━━━━━━
"""
        
        telegram_message += f"""
🕐 <b>Yuborilgan vaqt:</b> {timestamp}
🌐 <b>IP:</b> {ip_address}

━━━━━━━━━━━━━━━━━━━━━
<i>Grand Saxovat Restaurant</i>
🌐 grandsaxovat.uz
"""
        
        # Telegramga yuborish
        telegram_sent = send_telegram_message(telegram_message)
        
        if telegram_sent:
            logger.info(f"Bron qabul qilindi: {name}, {phone_formatted}, {date_formatted}")
            return JsonResponse({
                'success': True,
                'message': 'Bron so\'rovingiz muvaffaqiyatli yuborildi!'
            })
        else:
            # Telegram yuborilmasa ham foydalanuvchiga OK qaytaramiz
            logger.warning(f"Bron qabul qilindi, lekin Telegram yuborilmadi: {name}")
            return JsonResponse({
                'success': True,
                'message': 'Bron so\'rovingiz qabul qilindi!'
            })
        
    except Exception as e:
        logger.exception(f"Bron xatosi: {e}")
        return JsonResponse({
            'success': False,
            'message': 'Serverda xatolik yuz berdi. Iltimos qaytadan urinib ko\'ring.'
        }, status=500)


# ============================================
# YORDAMCHI FUNKSIYALAR
# ============================================
def get_client_ip(request):
    """Mijoz IP manzilini olish"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0].strip()
    else:
        ip = request.META.get('REMOTE_ADDR', "Noma'lum")
    return ip


def format_phone(phone):
    """Telefon raqamni formatlash"""
    # Faqat raqamlarni olish
    digits = ''.join(filter(str.isdigit, phone))
    
    # 998 bilan boshlanmasa qo'shish
    if len(digits) == 9:
        digits = '998' + digits
    elif digits.startswith('998') and len(digits) == 12:
        pass  # To'g'ri format
    
    # Formatlash
    if len(digits) == 12:
        return f"+{digits[0:3]} {digits[3:5]} {digits[5:8]} {digits[8:10]} {digits[10:12]}"
    
    return phone


def escape_html(text):
    """HTML maxsus belgilarni escape qilish"""
    if not text:
        return ''
    return (text
            .replace('&', '&amp;')
            .replace('<', '&lt;')
            .replace('>', '&gt;')
            .replace('"', '&quot;'))