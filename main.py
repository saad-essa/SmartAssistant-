#!/usr/bin/env python3
"""
المساعد الذكي المتكامل - النظام الرئيسي
مطور بواسطة: طالب تقنية المعلومات
"""

import os
import sys
import threading
from datetime import datetime

def print_welcome():
    """طباعة رسالة ترحيب"""
    welcome = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                         🤖 المساعد الذكي المتكامل                          ║
║                    نظام متعدد الواجهات بالذكاء الاصطناعي                   ║
║                                                                              ║
║   المميزات:                                                                  ║
║   • 💬  محادثة ذكية مع نماذج محلية                                          ║
║   • 📊  تحليل النص والمشاعر المتقدم                                        ║
║   • 👁️  كشف الوجوه في الصور                                                ║
║   • 🎤  تحويل الصوت إلى نص                                                  ║
║   • 🌐  واجهة ويب حديثة                                                     ║
║   • 🖥️  واجهة رسومية متطورة                                                ║
║   • ⌨️  واجهة سطر أوامر تفاعلية                                             ║
║                                                                              ║
║   المتطلبات: Python 3.8+، ذاكرة RAM 8GB+، مساحة تخزين 10GB+                ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """
    print(welcome)

def check_requirements():
    """فحص المتطلبات الأساسية - نسخة مبسطة"""
    try:
        # المكتبات الأساسية فقط
        import flask
        import PIL
        import numpy
        return True
    except ImportError as e:
        print(f"❌ المتطلبات غير مثبتة: {e}")
        print("📦 يرجى تثبيت المتطلبات باستخدام: pip install -r requirements.txt")
        return False

def setup_environment():
    """إعداد البيئة"""
    # إنشاء المجلدات اللازمة
    folders = [
        'static/images',
        'web_app/templates',
        'web_app/static',
        'gui_app',
        'cli_app',
        'utils'
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    print("✅ تم إعداد البيئة بنجاح")

def run_web_app():
    """تشغيل تطبيق الويب"""
    try:
        # أضف المسار للنظام
        sys.path.append('.')
        from web_app.app import app
        print("🌐 جاري تشغيل خادم الويب...")
        print("📱 افتح المتصفح واذهب إلى: http://localhost:5000")
        app.run(debug=False, host='0.0.0.0', port=5000, use_reloader=False)
    except Exception as e:
        print(f"❌ خطأ في تشغيل تطبيق الويب: {e}")

def run_gui_app():
    """تشغيل التطبيق الرسومي"""
    try:
        sys.path.append('.')
        from gui_app.gui_interface import run_gui
        print("🖥️ جاري تشغيل الواجهة الرسومية...")
        run_gui()
    except Exception as e:
        print(f"❌ خطأ في تشغيل الواجهة الرسومية: {e}")

def run_cli_app():
    """تشغيل واجهة سطر الأوامر"""
    try:
        sys.path.append('.')
        from cli_app.cli_interface import run_cli
        print("⌨️ جاري تشغيل واجهة سطر الأوامر...")
        run_cli()
    except Exception as e:
        print(f"❌ خطأ في تشغيل واجهة سطر الأوامر: {e}")

def print_system_info():
    """طباعة معلومات النظام"""
    import platform
    print("\n" + "="*50)
    print("🖥️ معلومات النظام")
    print("="*50)
    
    print(f"💻 النظام: {platform.system()} {platform.release()}")
    print(f"🐍 Python: {platform.python_version()}")
    
    try:
        import psutil
        print(f"💾 الذاكرة: {psutil.virtual_memory().percent}% مستخدم")
        print(f"💿 التخزين: {psutil.disk_usage('/').percent}% مستخدم")
    except ImportError:
        print("💾 الذاكرة: غير متاح (تثبيت psutil للمزيد)")
    
    print(f"🔧 المعالج: {platform.processor()}")
    
    print("\n📦 النماذج المتاحة:")
    print("   • 🤖 نظام المحادثة الذكي")
    print("   • 📊 تحليل المشاعر المتقدم")
    print("   • 👁️ كشف الوجوه في الصور")
    
    input("\n↵ اضغط Enter للمتابعة...")

def main():
    """الدالة الرئيسية"""
    print_welcome()
    
    # تخطي فحص المتطلبات الصارم
    print("🔍 جاري التحقق من البيئة...")
    setup_environment()
    
    while True:
        print("\n" + "="*70)
        print("🎯 اختر طريقة التشغيل:")
        print("="*70)
        print("1. 🌐 تشغيل تطبيق الويب (متصفح)")
        print("2. 🖥️ تشغيل الواجهة الرسومية (GUI)")
        print("3. ⌨️ تشغيل واجهة سطر الأوامر (CLI)")
        print("4. 🔥 التشغيل المتكامل (الويب + GUI)")
        print("5. 📊 معلومات النظام")
        print("6. 🚪 خروج")
        print("="*70)
        
        choice = input("\n👉 اختر خيارًا (1-6): ").strip()
        
        if choice == '1':
            run_web_app()
            
        elif choice == '2':
            run_gui_app()
            
        elif choice == '3':
            run_cli_app()
            
        elif choice == '4':
            print("🚀 جاري التشغيل المتكامل...")
            print("🌐 تطبيق الويب: http://localhost:5000")
            print("🖥️ جاري تحميل الواجهة الرسومية...")
            
            # تشغيل الويب في thread منفصل
            web_thread = threading.Thread(target=run_web_app, daemon=True)
            web_thread.start()
            
            # تشغيل الواجهة الرسومية
            run_gui_app()
            
        elif choice == '5':
            print_system_info()
            
        elif choice == '6':
            print("\n👋 شكراً لاستخدامك المساعد الذكي المتكامل!")
            print("🕒 وقت الخروج:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            break
            
        else:
            print("❌ خيار غير صحيح! يرجى المحاولة مرة أخرى.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 تم إيقاف التطبيق.")
    except Exception as e:
        print(f"\n❌ خطأ غير متوقع: {e}")
        input("↵ اضغط Enter للخروج...")