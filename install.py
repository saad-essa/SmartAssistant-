#!/usr/bin/env python3
"""
برنامج تثبيت المساعد الذكي المتكامل - نسخة مبسطة
"""

import os
import sys
import subprocess
import platform

def print_colored(text, color):
    """طباعة نص ملون"""
    colors = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'reset': '\033[0m'
    }
    print(f"{colors.get(color, '')}{text}{colors['reset']}")

def check_python_version():
    """فحص إصدار بايثون"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_colored("❌ Python 3.8 أو أحدث مطلوب", 'red')
        return False
    print_colored(f"✅ إصدار Python: {sys.version}", 'green')
    return True

def install_requirements():
    """تثبيت المتطلبات الأساسية فقط"""
    print_colored("📦 جاري تثبيت المتطلبات الأساسية...", 'blue')
    
    try:
        # قائمة بالمكتبات الأساسية فقط
        basic_packages = [
            'flask',
            'pillow',
            'numpy',
            'requests',
            'opencv-python',
            'customtkinter'
        ]
        
        for package in basic_packages:
            print_colored(f"📥 جاري تثبيت {package}...", 'yellow')
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        
        print_colored("✅ تم تثبيت المتطلبات الأساسية بنجاح", 'green')
        return True
        
    except subprocess.CalledProcessError as e:
        print_colored(f"❌ فشل تثبيت بعض المتطلبات: {e}", 'red')
        return False

def setup_environment():
    """إعداد البيئة"""
    print_colored("🔧 جاري إعداد البيئة...", 'blue')
    
    try:
        # إنشاء المجلدات
        folders = [
            'logs',
            'temp',
            'exports',
            'static/images',
            'web_app/templates',
            'web_app/static',
            'gui_app',
            'cli_app',
            'utils'
        ]
        
        for folder in folders:
            os.makedirs(folder, exist_ok=True)
            print_colored(f"📁 تم إنشاء مجلد: {folder}", 'green')
        
        return True
        
    except Exception as e:
        print_colored(f"❌ فشل إعداد البيئة: {e}", 'red')
        return False

def verify_installation():
    """التحقق من التثبيت الأساسي"""
    print_colored("🔍 جاري التحقق من التثبيت...", 'blue')
    
    try:
        # فحص المكتبات الأساسية فقط
        import flask
        import PIL
        import numpy
        import requests
        
        print_colored("✅ جميع المكتبات الأساسية مثبتة بشكل صحيح", 'green')
        
        # فحص النماذج المبسطة
        try:
            from web_app.ai_core import AICore
            ai = AICore()
            print_colored("✅ النماذج محملة وجاهزة", 'green')
        except:
            print_colored("⚠️  النماذج تحتاج تهيئة إضافية", 'yellow')
        
        return True
        
    except ImportError as e:
        print_colored(f"❌ مكتبة مفقودة: {e}", 'red')
        return False
    except Exception as e:
        print_colored(f"❌ خطأ في التحقق: {e}", 'red')
        return False

def main():
    """الدالة الرئيسية للتثبيت"""
    print_colored("🚀 بدء تثبيت المساعد الذكي المتكامل", 'blue')
    print_colored("=" * 50, 'yellow')
    
    steps = [
        ("فحص إصدار Python", check_python_version),
        ("تثبيت المتطلبات", install_requirements),
        ("إعداد البيئة", setup_environment),
        ("التحقق من التثبيت", verify_installation)
    ]
    
    all_success = True
    
    for step_name, step_func in steps:
        print_colored(f"\n📍 {step_name}...", 'yellow')
        if not step_func():
            all_success = False
            print_colored(f"⚠️  سيستمر التثبيت مع بعض القيود", 'yellow')
            break
    
    if all_success:
        print_colored("\n🎉 تم التثبيت بنجاح!", 'green')
    else:
        print_colored("\n⚠️  التثبيت مكتمل مع بعض القيود", 'yellow')
    
    print_colored("\n📖 كيفية الاستخدام:", 'blue')
    print_colored("   python main.py - لتشغيل النظام", 'green')
    print_colored("   python web_app/app.py - لتشغيل الويب فقط", 'green')
    
    print_colored("\n🔧 للمشاكل الشائعة:", 'blue')
    print_colored("   - تأكد من استخدام Python 3.8+", 'green')
    print_colored("   - جرب تشغيل كمسؤول إذا لزم الأمر", 'green')

if __name__ == "__main__":
    main()