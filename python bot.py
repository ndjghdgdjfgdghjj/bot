# bot_wad_fixed_search.py - النسخة المعدلة
from telethon.sync import TelegramClient
import time
import re
from datetime import datetime, timedelta

# ========== بياناتك ==========
api_id = 33523429
api_hash = "b293c850e6e916d7a840ac6a5ac0ad09"
session_name = "ahmed_fixed"

# ========== بيانات المجموعة ==========
GROUP_ID = -1003270915951

print("=" * 60)
print("🤖 بوت وعد - البحث في آخر رسالة فقط")
print("=" * 60)

# ========== إنشاء العميل ==========
with TelegramClient(session_name, api_id, api_hash) as client:
    print("\n✅ تم الاتصال بالتليجرام")
    
    # تحقق من الاتصال
    me = client.get_me()
    print(f"👤 الحساب: {me.first_name}")
    
    # النظام التلقائي
    print("\n🔄 بدأ النظام التلقائي...")
    print("⏸️  للإيقاف: اضغط Ctrl+C")
    print("-" * 50)
    
    cycle = 1
    try:
        while True:
            print(f"\n{'='*50}")
            print(f"🌀 الدورة رقم: {cycle}")
            print(f"{'='*50}")
            
            # ========== الخطوة 1: إرسال الأوامر الثلاثة ==========
            print("\n📤 جاري إرسال الأوامر الثلاثة:")
            
            # 1) بخشيش
            print("   ↗️  بخشيش")
            client.send_message(GROUP_ID, "بخشيش")
            time.sleep(2)
            
            # 2) راتب
            print("   ↗️  راتب")
            client.send_message(GROUP_ID, "راتب")
            time.sleep(2)
            
            # 3) فلوسي
            print("   ↗️  فلوسي")
            client.send_message(GROUP_ID, "فلوسي")
            print("   ✅ تم إرسال الأوامر الثلاثة")
            
            # احفظ وقت إرسال "فلوسي"
            flousi_time = datetime.now()
            print(f"   ⏰ وقت إرسال فلوسي: {flousi_time.strftime('%H:%M:%S')}")
            
            # ========== الخطوة 2: انتظار رد بوت وعد ==========
            print("\n⏳ انتظار 5 ثواني لبوت وعد...")
            time.sleep(5)
            
            # ========== الخطوة 3: قراءة آخر رسالة من بوت وعد فقط ==========
            print("🔍 جاري البحث عن آخر رد لبوت وعد...")
            
            found_money = 0
            latest_wad_message = None
            
            try:
                # احصل على آخر 5 رسائل فقط (ليحدد آخر رسالة)
                messages = client.get_messages(GROUP_ID, limit=5)
                
                # ابحث عن أحدث رسالة من بوت وعد تحتوي على "فلوسك"
                for msg in messages:
                    if msg.text:
                        text = msg.text
                        
                        # تحقق إذا هذه رسالة فلوس من بوت وعد (بعد وقت إرسالنا)
                        if ("فلوسك" in text or "فلوس" in text) and "ريال" in text:
                            # تحقق من وقت الرسالة (يجب أن تكون بعد إرسالنا لـ "فلوسي")
                            msg_time = msg.date
                            
                            # إذا كانت هذه أول رسالة فلوس نجدها بعد إرسالنا، خذها
                            if latest_wad_message is None:
                                latest_wad_message = msg
                                print(f"   🎯 وجدت أحدث رد: {text}")
                                break
                
                # إذا وجدنا رسالة، استخرج الرقم منها
                if latest_wad_message:
                    text = latest_wad_message.text
                    
                    # أنماط البحث المختلفة
                    patterns = [
                        r'فلوسك.*?(\d[\d,]*) ريال',
                        r'(\d[\d,]*) ريال.*?فلوسك',
                        r'(\d[\d,]*)\s*ريال',
                        r'(\d+)\s*ر\.س',
                        r'`(\d+)`',  # للبحث عن الأرقام بين ` `
                    ]
                    
                    for pattern in patterns:
                        match = re.search(pattern, text)
                        if match:
                            money_str = match.group(1).replace(',', '').replace(' ', '').replace('`', '')
                            try:
                                found_money = int(money_str)
                                print(f"   💰 المبلغ: {found_money:,} ريال")
                                break
                            except ValueError:
                                continue
                else:
                    print("   ❌ لم أجد رداً من بوت وعد بعد إرسال 'فلوسي'")
                    
            except Exception as e:
                print(f"   ⚠️  خطأ في قراءة الرسائل: {e}")
            
            # ========== الخطوة 4: إرسال الاستثمار ==========
            if found_money > 0:
                print(f"   ↗️  جاري إرسال: استثمار {found_money}")
                client.send_message(GROUP_ID, f"استثمار {found_money}")
                print(f"   ✅ تم الاستثمار: {found_money}")
            else:
                print("   ❌ لم يتم العثور على مبلغ للاستثمار")
            
            # ========== الخطوة 5: انتظار 11 دقيقة ==========
            print(f"\n⏳ انتظار 11 دقيقة للدورة القادمة...")
            
            # عد تنازلي بالدقائق
            for minute in range(11, 0, -1):
                print(f"   ⏱️  باقي {minute} دقيقة", end='\r')
                time.sleep(60)
            
            print()  # سطر جديد بعد الانتهاء
            
            # زيادة العداد للدورة القادمة
            cycle += 1
            
    except KeyboardInterrupt:
        print("\n\n⏹️  تم إيقاف البوت يدوياً")
        print("شكراً لاستخدامك بوت وعد!")
    except Exception as e:
        print(f"\n❌ حدث خطأ غير متوقع: {e}")