"""
أدوات مساعدة للمساعد الذكي المتكامل - نسخة مبسطة
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, Any, List

def setup_logging():
    """إعداد نظام التسجيل المبسط"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
    )

def create_directories():
    """إنشاء المجلدات اللازمة"""
    directories = [
        'logs',
        'temp',
        'exports',
        'static/images'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def save_conversation(conversation: List[Dict], filename: str = None):
    """حفظ المحادثة إلى ملف"""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"exports/conversation_{timestamp}.json"
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(conversation, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        logging.error(f"Failed to save conversation: {e}")
        return False

def load_conversation(filename: str):
    """تحميل محادثة من ملف"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        logging.error(f"Failed to load conversation: {e}")
        return []

def format_timestamp(timestamp = None):
    """تنسيق الطابع الزمني"""
    if timestamp is None:
        timestamp = datetime.now()
    return timestamp.strftime("%Y-%m-%d %H:%M:%S")

def get_file_size(file_path: str):
    """الحصول على حجم الملف بصيغة مقروءة"""
    try:
        size = os.path.getsize(file_path)
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} TB"
    except:
        return "غير معروف"

def validate_image_file(file_path: str):
    """التحقق من صحة ملف الصورة"""
    if not os.path.exists(file_path):
        return False
    
    valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif'}
    file_ext = os.path.splitext(file_path)[1].lower()
    return file_ext in valid_extensions

def validate_audio_file(file_path: str):
    """التحقق من صحة ملف الصوت"""
    if not os.path.exists(file_path):
        return False
    
    valid_extensions = {'.wav', '.mp3', '.m4a', '.ogg'}
    file_ext = os.path.splitext(file_path)[1].lower()
    return file_ext in valid_extensions

def cleanup_temp_files(max_age_hours: int = 24):
    """تنظيف الملفات المؤقتة القديمة"""
    temp_dir = 'temp'
    if not os.path.exists(temp_dir):
        return
    
    now = datetime.now()
    for filename in os.listdir(temp_dir):
        file_path = os.path.join(temp_dir, filename)
        if os.path.isfile(file_path):
            try:
                file_time = datetime.fromtimestamp(os.path.getctime(file_path))
                age_hours = (now - file_time).total_seconds() / 3600
                if age_hours > max_age_hours:
                    os.remove(file_path)
                    logging.info(f"Deleted temp file: {filename}")
            except Exception as e:
                logging.error(f"Failed to delete temp file {filename}: {e}")

class PerformanceTimer:
    """أداة قياس أداء الكود"""
    
    def __init__(self, operation_name: str = "Operation"):
        self.operation_name = operation_name
        self.start_time = None
    
    def __enter__(self):
        self.start_time = datetime.now()
        logging.info(f"Starting {self.operation_name}...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = datetime.now()
        duration = (end_time - self.start_time).total_seconds()
        logging.info(f"Completed {self.operation_name} in {duration:.2f} seconds")
        
        if exc_type is not None:
            logging.error(f"{self.operation_name} failed with error: {exc_val}")

def format_confidence(confidence: float):
    """تنسيق مستوى الثقة"""
    if confidence >= 0.9:
        return "عالي جداً 🟢"
    elif confidence >= 0.7:
        return "عالي 🟡"
    elif confidence >= 0.5:
        return "متوسط 🟠"
    else:
        return "منخفض 🔴"

def get_system_info():
    """الحصول على معلومات النظام"""
    import platform
    
    system_info = {
        'os': f"{platform.system()} {platform.release()}",
        'python_version': platform.python_version(),
        'timestamp': format_timestamp()
    }
    
    try:
        import psutil
        system_info['memory_usage'] = f"{psutil.virtual_memory().percent}%"
        system_info['disk_usage'] = f"{psutil.disk_usage('/').percent}%"
        system_info['cpu_cores'] = psutil.cpu_count()
    except ImportError:
        system_info['memory_usage'] = "غير متاح"
        system_info['disk_usage'] = "غير متاح"
        system_info['cpu_cores'] = "غير متاح"
    
    return system_info

def safe_import(module_name):
    """استيراد آمن للمكتبات"""
    try:
        return __import__(module_name)
    except ImportError:
        return None

# تهيئة التسجيل عند تحميل الموديول
setup_logging()