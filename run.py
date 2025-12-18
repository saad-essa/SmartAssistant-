#!/usr/bin/env python3
"""
ملف تشغيل بديل يتجاوز فحص المتطلبات
"""

import os
import sys
import threading

def setup_environment():
    """إعداد البيئة بدون فحص متطلبات"""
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
    
    print("✅ تم إعداد البيئة")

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

def main():
    """الدالة الرئيسية"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║                    🤖 المساعد الذكي المتكامل                 ║
║                 (وضع التشغيل المباشر)                        ║
╚════════════════════════════════════════════════════════════════╝
    """)
    
    setup_environment()
    
    while True:
        print("\n" + "="*60)
        print("🎯 اختر طريقة التشغيل:")
        print("1. 🌐 تشغيل تطبيق الويب")
        print("2. 🖥️ تشغيل الواجهة الرسومية") 
        print("3. ⌨️ تشغيل واجهة سطر الأوامر")
        print("4. 🚪 خروج")
        print("="*60)
        
        choice = input("\n👉 اختر خيارًا (1-4): ").strip()
        
        if choice == '1':
            run_web_app()
        elif choice == '2':
            run_gui_app()
        elif choice == '3':
            run_cli_app()
        elif choice == '4':
            print("👋 مع السلامة!")
            break
        else:
            print("❌ خيار غير صحيح!")

if __name__ == "__main__":
    main()