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
    from ai_core_online import ai_processor
    print("✅ تم تحميل نواة الذكاء الاصطناعي المتصل بالإنترنت")
except ImportError as e:
    print(f"❌ خطأ في الاستيراد: {e}")
    # نسخة احتياطية
    from web_app.ai_core import ai_processor
    print("⚠️  تم التحميل في الوضع المحلي")

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'ai_online_secret_2024'

# إنشاء المجلدات اللازمة
os.makedirs('static/images', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def api_chat():
    """واجهة المحادثة الذكية"""
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'success': False,
                'error': 'الرسالة فارغة'
            })
        
        print(f"📨 رسالة مستخدم: {user_message}")
        response, new_history = ai_processor.chat_with_ai(user_message, [])
        print(f"🤖 رد المساعد: {response[:50]}...")
        
        return jsonify({
            'success': True,
            'response': response,
            'history': new_history
        })
    except Exception as e:
        print(f"❌ خطأ في المحادثة: {e}")
        return jsonify({
            'success': False,
            'error': str(e),
            'response': 'عذراً، حدث خطأ في المعالجة. يرجى المحاولة مرة أخرى.'
        })

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """تحليل النص والمشاعر"""
    try:
        data = request.json
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({
                'success': False,
                'error': 'النص فارغ'
            })
        
        print(f"📊 تحليل نص: {len(text)} حرف")
        sentiment_result = ai_processor.analyze_sentiment_advanced(text)
        
        return jsonify({
            'success': True,
            'sentiment': sentiment_result
        })
    except Exception as e:
        print(f"❌ خطأ في تحليل النص: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/detect_faces', methods=['POST'])
def api_detect_faces():
    """كشف الوجوه في الصور"""
    try:
        if 'image' not in request.files:
            return jsonify({
                'success': False, 
                'error': 'لم يتم تحميل صورة'
            })
        
        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({
                'success': False,
                'error': 'لم يتم اختيار صورة'
            })
        
        # حفظ الصورة مؤقتاً
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        temp_path = f'static/images/temp_image_{timestamp}.jpg'
        image_file.save(temp_path)
        
        print(f"🖼️ معالجة صورة: {image_file.filename}")
        result = ai_processor.detect_faces_advanced(temp_path)
        
        return jsonify({
            'success': True,
            'result': result
        })
    except Exception as e:
        print(f"❌ خطأ في معالجة الصورة: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/advanced_analysis', methods=['POST'])
def api_advanced_analysis():
    """تحليل نص متقدم"""
    try:
        data = request.json
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({
                'success': False,
                'error': 'النص فارغ'
            })
        
        print(f"📈 تحليل متقدم لنص: {len(text)} حرف")
        advanced_result = ai_processor.advanced_text_analysis(text)
        
        return jsonify({
            'success': True,
            'advanced_analysis': advanced_result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/stats', methods=['GET'])
def api_stats():
    """الحصول على إحصائيات النظام"""
    try:
        stats = ai_processor.get_system_stats()
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

def open_browser():
    """فتح المتصفح تلقائياً"""
    time.sleep(3)
    webbrowser.open("http://localhost:5000")

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🤖 المساعد الذكي المتكامل - الإصدار المتصل بالإنترنت")
    print("="*60)
    print("🌐 جاري تشغيل خادم الويب...")
    print("📱 سيفتح المتصفح تلقائياً خلال 3 ثوانٍ")
    print("🔗 أو انتقل يدوياً إلى: http://localhost:5000")
    print("💡 المميزات: محادثات ذكية - تحليل نصوص - معالجة صور")
    print("="*60)
    
    # فتح المتصفح تلقائياً
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    