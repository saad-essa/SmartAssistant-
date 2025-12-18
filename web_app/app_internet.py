import sys
import os
import webbrowser
import threading
import time

# إضافة المسار الرئيسي
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

try:
    from ai_core_internet import ai_processor
    print("✅ تم تحميل النظام المتصل بالإنترنت!")
except ImportError as e:
    print(f"❌ خطأ: {e}")
    from web_app.ai_core import ai_processor
    print("⚠️  تم التحميل بالنسخة المحلية")

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'internet_ai_secret_2024'

# إنشاء المجلدات
os.makedirs('static/images', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def api_chat():
    """محادثة متصلة بالإنترنت"""
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'success': False, 'error': 'الرسالة فارغة'})
        
        print(f"🌐 رسالة: {user_message}")
        response, new_history = ai_processor.chat_with_ai(user_message, [])
        print(f"🤖 رد إنترنت: {response[:80]}...")
        
        return jsonify({
            'success': True,
            'response': response,
            'history': new_history
        })
    except Exception as e:
        print(f"❌ خطأ: {e}")
        return jsonify({
            'success': False,
            'error': str(e),
            'response': 'أهلاً! 🌟 أنا المساعد المتصل بالإنترنت. اسألني عن الأخبار، الطقس، القرآن، أو المعلومات!'
        })

# ... (بقية الـ APIs تبقى كما هي)

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    try:
        data = request.json
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'success': False, 'error': 'النص فارغ'})
        
        sentiment_result = ai_processor.analyze_sentiment_advanced(text)
        return jsonify({'success': True, 'sentiment': sentiment_result})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/detect_faces', methods=['POST'])
def api_detect_faces():
    try:
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': 'لم يتم تحميل صورة'})
        
        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({'success': False, 'error': 'لم يتم اختيار صورة'})
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        temp_path = f'static/images/temp_image_{timestamp}.jpg'
        image_file.save(temp_path)
        
        result = ai_processor.detect_faces_advanced(temp_path)
        return jsonify({'success': True, 'result': result})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/stats', methods=['GET'])
def api_stats():
    try:
        stats = ai_processor.get_system_stats()
        return jsonify({'success': True, 'stats': stats})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

def open_browser():
    time.sleep(2)
    webbrowser.open("http://localhost:5000")

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🌐 المساعد الذكي - متصل بالإنترنت")
    print("="*60)
    print("🚀 جاري التشغيل...")
    print("📡 الخدمات المتاحة: الأخبار، الطقس، القرآن، المعلومات")
    print("💬 جرب: 'أخبار' أو 'طقس' أو 'آية' أو 'معلومة'")
    print("="*60)
    
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)