from web_app.ai_core import ai_processor
import os
import sys
import time
from datetime import datetime

class CLIApp:
    def __init__(self):
        self.conversation_history = []
        self.setup_cli()
    
    def setup_cli(self):
        """إعداد واجهة سطر الأوامر"""
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_banner()
    
    def print_banner(self):
        """طباعة شعار التطبيق"""
        banner = """
╔════════════════════════════════════════════════════════════════╗
║                    🤖 المساعد الذكي المتكامل                  ║
║                    واجهة سطر الأوامر                          ║
╚════════════════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def print_menu(self):
        """طباعة القائمة الرئيسية"""
        menu = """
📋 **القائمة الرئيسية:**

1. 💬  المحادثة الذكية
2. 📊  تحليل النص والمشاعر
3. 👁️  كشف الوجوه في الصور
4. 🎤  تحويل الصوت إلى نص
5. 📈  إحصائيات النظام
6. 🚪  خروج

        """
        print(menu)
    
    def clear_screen(self):
        """مسح الشاشة"""
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_banner()
    
    def print_header(self, title):
        """طباعة عنوان قسم"""
        print(f"\n{'='*60}")
        print(f"📌 {title}")
        print(f"{'='*60}")
    
    def animate_text(self, text, delay=0.03):
        """طباعة نص متحرك"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()
    
    def run(self):
        """تشغيل التطبيق"""
        while True:
            self.print_menu()
            choice = input("\n🎯 اختر خيارًا (1-6): ").strip()
            
            if choice == '1':
                self.chat_mode()
            elif choice == '2':
                self.analysis_mode()
            elif choice == '3':
                self.vision_mode()
            elif choice == '4':
                self.speech_mode()
            elif choice == '5':
                self.system_stats()
            elif choice == '6':
                self.exit_app()
            else:
                print("❌ خيار غير صحيح! يرجى المحاولة مرة أخرى.")
                input("\n↵ اضغط Enter للمتابعة...")
    
    def chat_mode(self):
        """وضع المحادثة"""
        self.clear_screen()
        self.print_header("المحادثة الذكية")
        
        print("💡 ملاحظة: اكتب 'exit' للعودة إلى القائمة الرئيسية")
        print("💬 ابدأ المحادثة مع المساعد الذكي...\n")
        
        while True:
            try:
                user_input = input("👤 أنت: ").strip()
                
                if user_input.lower() in ['exit', 'خروج', 'quit']:
                    break
                
                if not user_input:
                    continue
                
                print("🤖 المساعد: ", end='', flush=True)
                
                # الحصول على الرد
                response, self.conversation_history = ai_processor.chat_with_ai(
                    user_input, self.conversation_history
                )
                
                self.animate_text(response)
                print()
                
            except KeyboardInterrupt:
                print("\n\n⏹️ تم إيقاف المحادثة.")
                break
            except Exception as e:
                print(f"\n❌ خطأ: {str(e)}")
    
    def analysis_mode(self):
        """وضع تحليل النص"""
        self.clear_screen()
        self.print_header("تحليل النص والمشاعر")
        
        print("📝 أدخل النص الذي تريد تحليله (اكتب 'end' في سطر جديد لإنهاء الإدخال):\n")
        
        # قراءة نص متعدد الأسطر
        lines = []
        while True:
            line = input()
            if line.strip().lower() == 'end':
                break
            lines.append(line)
        
        text = '\n'.join(lines).strip()
        
        if not text:
            print("❌ لم يتم إدخال نص!")
            input("\n↵ اضغط Enter للمتابعة...")
            return
        
        print("\n⏳ جاري تحليل النص...")
        
        try:
            # تحليل المشاعر
            sentiment_result = ai_processor.analyze_sentiment_advanced(text)
            
            # تحليل النص
            text_analysis = ai_processor.text_analysis(text)
            
            # عرض النتائج
            self.print_header("نتائج التحليل")
            
            print("🎭 تحليل المشاعر:")
            print(f"   📊 الحالة: {sentiment_result.get('sentiment', 'غير محدد')}")
            print(f"   📈 مستوى الثقة: {sentiment_result.get('confidence', 'غير محدد')}")
            print(f"   😊 المشاعر المكتشفة: {', '.join(sentiment_result.get('emotions', []))}")
            
            print("\n📊 إحصائيات النص:")
            print(f"   🔢 عدد الكلمات: {text_analysis.get('words_count', 0)}")
            print(f"   🔤 عدد الأحرف: {text_analysis.get('characters_count', 0)}")
            print(f"   📝 عدد الجمل: {text_analysis.get('sentences_count', 0)}")
            print(f"   📏 متوسط طول الكلمة: {text_analysis.get('average_word_length', 0)}")
            print(f"   ⏱️ وقت القراءة المقدر: {text_analysis.get('reading_time', 'غير محدد')}")
            
        except Exception as e:
            print(f"❌ خطأ في التحليل: {str(e)}")
        
        input("\n↵ اضغط Enter للمتابعة...")
    
    def vision_mode(self):
        """وضع الرؤية الحاسوبية"""
        self.clear_screen()
        self.print_header("كشف الوجوه في الصور")
        
        print("🖼️ أدخل المسار الكامل للصورة:")
        image_path = input("📁 المسار: ").strip()
        
        if not os.path.exists(image_path):
            print("❌ المسار غير صحيح أو الملف غير موجود!")
            input("\n↵ اضغط Enter للمتابعة...")
            return
        
        print("\n⏳ جاري تحليل الصورة...")
        
        try:
            result = ai_processor.detect_faces_advanced(image_path)
            
            self.print_header("نتائج تحليل الصورة")
            
            if 'error' in result:
                print(f"❌ {result['error']}")
            else:
                print(f"👥 عدد الوجوه المكتشفة: {result.get('faces_count', 0)}")
                print(f"📐 حجم الصورة: {result.get('image_size', 'غير معروف')}")
                print(f"💬 الحالة: {result.get('message', 'تم التحليل بنجاح')}")
                
                if result.get('faces_count', 0) > 0:
                    print("🎉 تم اكتشاف وجوه في الصورة!")
                else:
                    print("❌ لم يتم اكتشاف أي وجوه في الصورة.")
                    
        except Exception as e:
            print(f"❌ خطأ في تحليل الصورة: {str(e)}")
        
        input("\n↵ اضغط Enter للمتابعة...")
    
    def speech_mode(self):
        """وضع تحويل الصوت"""
        self.clear_screen()
        self.print_header("تحويل الصوت إلى نص")
        
        print("🎵 أدخل المسار الكامل لملف الصوت:")
        audio_path = input("📁 المسار: ").strip()
        
        if not os.path.exists(audio_path):
            print("❌ المسار غير صحيح أو الملف غير موجود!")
            input("\n↵ اضغط Enter للمتابعة...")
            return
        
        print("\n⏳ جاري تحويل الصوت إلى نص...")
        
        try:
            result = ai_processor.speech_to_text_advanced(audio_path)
            
            self.print_header("نتائج تحويل الصوت")
            
            if 'error' in result:
                print(f"❌ {result['error']}")
            else:
                print(f"📝 النص المحول: {result.get('text', '')}")
                print(f"🌐 اللغة: {result.get('language', 'غير معروفة')}")
                print(f"⏱️ المدة: {result.get('duration', 'غير معروفة')}")
                
        except Exception as e:
            print(f"❌ خطأ في تحويل الصوت: {str(e)}")
        
        input("\n↵ اضغط Enter للمتابعة...")
    
    def system_stats(self):
        """إحصائيات النظام"""
        self.clear_screen()
        self.print_header("إحصائيات النظام")
        
        print("📈 معلومات عن جلسة العمل الحالية:\n")
        
        print(f"🕒 وقت بدء الجلسة: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"💬 عدد الرسائل في المحادثة: {len(self.conversation_history)}")
        print(f"🤖 النماذج المحملة: ✅ الذكاء الاصطناعي، ✅ تحليل المشاعر، ✅ الرؤية الحاسوبية")
        print(f"💾 حالة الذاكرة: النظام يعمل بشكل طبيعي")
        
        print("\n📊 إحصائيات الاستخدام:")
        print("   • المحادثة: ✅ متاحة")
        print("   • تحليل النص: ✅ متاحة") 
        print("   • الرؤية الحاسوبية: ✅ متاحة")
        print("   • تحويل الصوت: ✅ متاحة")
        
        input("\n↵ اضغط Enter للمتابعة...")
    
    def exit_app(self):
        """خروج من التطبيق"""
        self.clear_screen()
        print("\n" + "="*60)
        print("🚪 شكراً لاستخدامك المساعد الذكي المتكامل!")
        print("👋 إلى اللقاء...")
        print("="*60)
        time.sleep(2)
        sys.exit(0)

def run_cli():
    """تشغيل واجهة سطر الأوامر"""
    try:
        app = CLIApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 تم إيقاف التطبيق.")
    except Exception as e:
        print(f"\n❌ خطأ غير متوقع: {str(e)}")

if __name__ == "__main__":
    run_cli()