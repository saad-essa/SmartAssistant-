import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import customtkinter as ctk
from web_app.ai_core import ai_processor
import threading
import os
import cv2

# إعداد المظهر
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class ModernAIApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("المساعد الذكي المتكامل - واجهة رسومية")
        self.geometry("1000x700")
        self.minsize(900, 600)
        
        # إعداد المتغيرات
        self.conversation_history = []
        self.current_image = None
        
        self.setup_ui()
        
    def setup_ui(self):
        """إنشاء واجهة المستخدم"""
        # إنشاء الشبكة الرئيسية
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        
        # الشريط الجانبي
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(6, weight=1)
        
        # عنوان الشريط الجانبي
        self.logo_label = ctk.CTkLabel(
            self.sidebar, 
            text="المساعد الذكي",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=20)
        
        # أزرار التنقل
        self.chat_button = ctk.CTkButton(
            self.sidebar, 
            text="💬 المحادثة الذكية",
            command=self.show_chat_tab,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.chat_button.grid(row=1, column=0, padx=20, pady=10)
        
        self.analysis_button = ctk.CTkButton(
            self.sidebar,
            text="📊 تحليل النص",
            command=self.show_analysis_tab,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.analysis_button.grid(row=2, column=0, padx=20, pady=10)
        
        self.vision_button = ctk.CTkButton(
            self.sidebar,
            text="👁️ الرؤية الحاسوبية", 
            command=self.show_vision_tab,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.vision_button.grid(row=3, column=0, padx=20, pady=10)
        
        self.speech_button = ctk.CTkButton(
            self.sidebar,
            text="🎤 تحويل الصوت",
            command=self.show_speech_tab,
            height=40, 
            font=ctk.CTkFont(size=14)
        )
        self.speech_button.grid(row=4, column=0, padx=20, pady=10)
        
        # معلومات النظام
        self.system_info = ctk.CTkLabel(
            self.sidebar,
            text="🟢 النظام يعمل بشكل طبيعي",
            font=ctk.CTkFont(size=12)
        )
        self.system_info.grid(row=7, column=0, padx=20, pady=20)
        
        # المنطقة الرئيسية
        self.main_area = ctk.CTkFrame(self, corner_radius=0)
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.grid_rowconfigure(0, weight=1)
        self.main_area.grid_columnconfigure(0, weight=1)
        
        # إنشاء التبويبات
        self.setup_tabs()
        
        # إظهار التبويب الأول
        self.show_chat_tab()
    
    def setup_tabs(self):
        """إنشاء محتوى التبويبات"""
        self.tabs = {}
        
        # تبويب المحادثة
        self.tabs["chat"] = ctk.CTkFrame(self.main_area)
        self.setup_chat_tab()
        
        # تبويب التحليل
        self.tabs["analysis"] = ctk.CTkFrame(self.main_area) 
        self.setup_analysis_tab()
        
        # تبويب الرؤية
        self.tabs["vision"] = ctk.CTkFrame(self.main_area)
        self.setup_vision_tab()
        
        # تبويب الصوت
        self.tabs["speech"] = ctk.CTkFrame(self.main_area)
        self.setup_speech_tab()
    
    def setup_chat_tab(self):
        """إنشاء واجهة المحادثة"""
        tab = self.tabs["chat"]
        tab.grid_rowconfigure(0, weight=1)
        tab.grid_columnconfigure(0, weight=1)
        
        # إطار المحادثة
        chat_frame = ctk.CTkFrame(tab)
        chat_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        chat_frame.grid_rowconfigure(0, weight=1)
        chat_frame.grid_columnconfigure(0, weight=1)
        
        # عناوين
        title_label = ctk.CTkLabel(
            chat_frame,
            text="💬 المحادثة الذكية مع المساعد",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=20, pady=10, sticky="w")
        
        # منطقة الرسائل
        self.chat_display = ctk.CTkTextbox(
            chat_frame,
            wrap="word",
            font=ctk.CTkFont(size=14),
            state="disabled"
        )
        self.chat_display.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        
        # إطار الإدخال
        input_frame = ctk.CTkFrame(chat_frame)
        input_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        input_frame.grid_columnconfigure(0, weight=1)
        
        self.chat_input = ctk.CTkEntry(
            input_frame,
            placeholder_text="اكتب رسالتك هنا...",
            font=ctk.CTkFont(size=14),
            height=40
        )
        self.chat_input.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.chat_input.bind("<Return>", lambda e: self.send_chat_message())
        
        self.send_button = ctk.CTkButton(
            input_frame,
            text="إرسال",
            command=self.send_chat_message,
            width=80,
            height=40
        )
        self.send_button.grid(row=0, column=1)
        
        # أزرار التحكم
        control_frame = ctk.CTkFrame(chat_frame)
        control_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=10)
        
        clear_button = ctk.CTkButton(
            control_frame,
            text="🗑️ مسح المحادثة",
            command=self.clear_chat,
            width=120
        )
        clear_button.pack(side="right", padx=5)
        
        export_button = ctk.CTkButton(
            control_frame,
            text="📤 تصدير المحادثة", 
            command=self.export_chat,
            width=120
        )
        export_button.pack(side="right", padx=5)
    
    def setup_analysis_tab(self):
        """إنشاء واجهة تحليل النص"""
        tab = self.tabs["analysis"]
        tab.grid_rowconfigure(1, weight=1)
        tab.grid_columnconfigure(0, weight=1)
        
        title_label = ctk.CTkLabel(
            tab,
            text="📊 تحليل النص والمشاعر المتقدم",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        # منطقة إدخال النص
        input_frame = ctk.CTkFrame(tab)
        input_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        input_frame.grid_rowconfigure(0, weight=1)
        input_frame.grid_columnconfigure(0, weight=1)
        
        self.analysis_text = ctk.CTkTextbox(
            input_frame,
            wrap="word",
            font=ctk.CTkFont(size=14),
            scrollbar_button_color="#3498db"
        )
        self.analysis_text.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        # أزرار التحليل
        button_frame = ctk.CTkFrame(tab)
        button_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        
        analyze_button = ctk.CTkButton(
            button_frame,
            text="🔍 تحليل النص",
            command=self.analyze_text,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        analyze_button.pack(side="right", padx=10)
        
        clear_button = ctk.CTkButton(
            button_frame,
            text="مسح النص",
            command=self.clear_analysis_text,
            height=40
        )
        clear_button.pack(side="right", padx=10)
        
        # منطقة النتائج
        self.analysis_results = ctk.CTkTextbox(
            tab,
            wrap="word",
            font=ctk.CTkFont(size=13),
            state="disabled",
            height=200
        )
        self.analysis_results.grid(row=3, column=0, sticky="ew", padx=20, pady=20)
    
    def setup_vision_tab(self):
        """إنشاء واجهة الرؤية الحاسوبية"""
        tab = self.tabs["vision"]
        tab.grid_rowconfigure(1, weight=1)
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_columnconfigure(1, weight=1)
        
        title_label = ctk.CTkLabel(
            tab,
            text="👁️ كشف الوجوه في الصور",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=20, sticky="w")
        
        # منطقة تحميل الصور
        upload_frame = ctk.CTkFrame(tab)
        upload_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        
        upload_label = ctk.CTkLabel(
            upload_frame,
            text="اختر صورة للتحليل:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        upload_label.pack(pady=10)
        
        self.upload_button = ctk.CTkButton(
            upload_frame,
            text="📁 اختيار صورة",
            command=self.upload_image,
            height=40
        )
        self.upload_button.pack(pady=10)
        
        self.image_label = ctk.CTkLabel(
            upload_frame,
            text="لم يتم اختيار صورة",
            font=ctk.CTkFont(size=12)
        )
        self.image_label.pack(pady=10)
        
        # منطقة النتائج
        results_frame = ctk.CTkFrame(tab)
        results_frame.grid(row=1, column=1, sticky="nsew", padx=20, pady=10)
        results_frame.grid_rowconfigure(1, weight=1)
        
        results_label = ctk.CTkLabel(
            results_frame,
            text="نتائج التحليل:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        results_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.vision_results = ctk.CTkTextbox(
            results_frame,
            wrap="word",
            font=ctk.CTkFont(size=13),
            state="disabled"
        )
        self.vision_results.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        
        # معاينة الصورة
        self.image_preview = ctk.CTkLabel(
            upload_frame,
            text="",
            width=300,
            height=200
        )
        self.image_preview.pack(pady=10)
    
    def setup_speech_tab(self):
        """إنشاء واجهة تحويل الصوت"""
        tab = self.tabs["speech"]
        tab.grid_rowconfigure(1, weight=1)
        tab.grid_columnconfigure(0, weight=1)
        
        title_label = ctk.CTkLabel(
            tab,
            text="🎤 تحويل الصوت إلى نص",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        # عناصر التحكم
        control_frame = ctk.CTkFrame(tab)
        control_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        
        self.record_button = ctk.CTkButton(
            control_frame,
            text="🎤 بدء التسجيل",
            command=self.toggle_recording,
            height=50,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#e74c3c",
            hover_color="#c0392b"
        )
        self.record_button.pack(pady=20)
        
        upload_label = ctk.CTkLabel(
            control_frame,
            text="أو رفع ملف صوتي:",
            font=ctk.CTkFont(size=14)
        )
        upload_label.pack(pady=10)
        
        self.upload_audio_button = ctk.CTkButton(
            control_frame,
            text="📁 اختيار ملف صوتي",
            command=self.upload_audio_file,
            height=40
        )
        self.upload_audio_button.pack(pady=10)
        
        # منطقة النتائج
        self.speech_results = ctk.CTkTextbox(
            tab,
            wrap="word", 
            font=ctk.CTkFont(size=14),
            state="normal",
            height=200
        )
        self.speech_results.grid(row=2, column=0, sticky="ew", padx=20, pady=20)
    
    def show_tab(self, tab_name):
        """إظهار تبويب معين وإخفاء الآخرين"""
        for tab in self.tabs.values():
            tab.grid_forget()
        
        self.tabs[tab_name].grid(row=0, column=0, sticky="nsew")
    
    def show_chat_tab(self):
        self.show_tab("chat")
        self.chat_button.configure(fg_color="#2b5797")
        self.analysis_button.configure(fg_color=("gray75", "gray25"))
        self.vision_button.configure(fg_color=("gray75", "gray25"))
        self.speech_button.configure(fg_color=("gray75", "gray25"))
    
    def show_analysis_tab(self):
        self.show_tab("analysis")
        self.analysis_button.configure(fg_color="#2b5797")
        self.chat_button.configure(fg_color=("gray75", "gray25"))
        self.vision_button.configure(fg_color=("gray75", "gray25"))
        self.speech_button.configure(fg_color=("gray75", "gray25"))
    
    def show_vision_tab(self):
        self.show_tab("vision")
        self.vision_button.configure(fg_color="#2b5797")
        self.chat_button.configure(fg_color=("gray75", "gray25"))
        self.analysis_button.configure(fg_color=("gray75", "gray25"))
        self.speech_button.configure(fg_color=("gray75", "gray25"))
    
    def show_speech_tab(self):
        self.show_tab("speech")
        self.speech_button.configure(fg_color="#2b5797")
        self.chat_button.configure(fg_color=("gray75", "gray25"))
        self.analysis_button.configure(fg_color=("gray75", "gray25"))
        self.vision_button.configure(fg_color=("gray75", "gray25"))
    
    def send_chat_message(self):
        """إرسال رسالة في المحادثة"""
        message = self.chat_input.get().strip()
        if not message:
            return
        
        # إضافة رسالة المستخدم
        self.add_to_chat(f"أنت: {message}", "user")
        self.chat_input.delete(0, tk.END)
        
        # إرسال للذكاء الاصطناعي في thread منفصل
        threading.Thread(target=self.get_ai_response, args=(message,), daemon=True).start()
    
    def get_ai_response(self, message):
        """الحصول على رد من الذكاء الاصطناعي"""
        try:
            response, self.conversation_history = ai_processor.chat_with_ai(
                message, self.conversation_history
            )
            
            # تحديث الواجهة في thread الرئيسي
            self.after(0, lambda: self.add_to_chat(f"المساعد: {response}", "ai"))
            
        except Exception as e:
            self.after(0, lambda: self.add_to_chat(f"خطأ: {str(e)}", "error"))
    
    def add_to_chat(self, message, sender):
        """إضافة رسالة إلى المحادثة"""
        self.chat_display.configure(state="normal")
        
        # تلوين الرسائل حسب المرسل
        if sender == "user":
            tag = "user"
            self.chat_display.tag_config("user", foreground="#2b5797")
        elif sender == "ai":
            tag = "ai" 
            self.chat_display.tag_config("ai", foreground="#2ecc71")
        else:
            tag = "error"
            self.chat_display.tag_config("error", foreground="#e74c3c")
        
        self.chat_display.insert("end", f"{message}\n\n", tag)
        self.chat_display.see("end")
        self.chat_display.configure(state="disabled")
    
    def clear_chat(self):
        """مسح المحادثة"""
        self.chat_display.configure(state="normal")
        self.chat_display.delete("1.0", "end")
        self.chat_display.configure(state="disabled")
        self.conversation_history = []
        self.add_to_chat("المساعد: أهلاً بك! كيف يمكنني مساعدتك اليوم؟", "ai")
    
    def export_chat(self):
        """تصدير المحادثة إلى ملف"""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(self.chat_display.get("1.0", "end"))
                messagebox.showinfo("نجاح", "تم تصدير المحادثة بنجاح!")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل التصدير: {str(e)}")
    
    def analyze_text(self):
        """تحليل النص"""
        text = self.analysis_text.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("تحذير", "يرجى إدخال نص للتحليل")
            return
        
        # التحليل في thread منفصل
        threading.Thread(target=self.perform_text_analysis, args=(text,), daemon=True).start()
    
    def perform_text_analysis(self, text):
        """تنفيذ تحليل النص"""
        try:
            sentiment_result = ai_processor.analyze_sentiment_advanced(text)
            text_analysis = ai_processor.text_analysis(text)
            
            # بناء النتائج
            result_text = "📊 نتائج تحليل النص:\n\n"
            result_text += f"📝 تحليل المشاعر:\n"
            result_text += f"   • الحالة: {sentiment_result.get('sentiment', 'غير محدد')}\n"
            result_text += f"   • الثقة: {sentiment_result.get('confidence', 'غير محدد')}\n"
            result_text += f"   • المشاعر: {', '.join(sentiment_result.get('emotions', []))}\n\n"
            
            result_text += f"📈 إحصائيات النص:\n"
            result_text += f"   • عدد الكلمات: {text_analysis.get('words_count', 0)}\n"
            result_text += f"   • عدد الأحرف: {text_analysis.get('characters_count', 0)}\n"
            result_text += f"   • عدد الجمل: {text_analysis.get('sentences_count', 0)}\n"
            result_text += f"   • متوسط طول الكلمة: {text_analysis.get('average_word_length', 0)}\n"
            result_text += f"   • وقت القراءة: {text_analysis.get('reading_time', 'غير محدد')}\n"
            
            # تحديث الواجهة
            self.after(0, lambda: self.display_analysis_results(result_text))
            
        except Exception as e:
            self.after(0, lambda: self.display_analysis_results(f"❌ خطأ في التحليل: {str(e)}"))
    
    def display_analysis_results(self, results):
        """عرض نتائج التحليل"""
        self.analysis_results.configure(state="normal")
        self.analysis_results.delete("1.0", "end")
        self.analysis_results.insert("1.0", results)
        self.analysis_results.configure(state="disabled")
    
    def clear_analysis_text(self):
        """مسح نص التحليل"""
        self.analysis_text.delete("1.0", "end")
        self.analysis_results.configure(state="normal")
        self.analysis_results.delete("1.0", "end")
        self.analysis_results.configure(state="disabled")
    
    def upload_image(self):
        """تحميل صورة للتحليل"""
        filename = filedialog.askopenfilename(
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        if filename:
            try:
                # عرض معاينة الصورة
                image = Image.open(filename)
                image.thumbnail((300, 200))
                photo = ImageTk.PhotoImage(image)
                
                self.image_preview.configure(image=photo)
                self.image_preview.image = photo
                self.image_label.configure(text=os.path.basename(filename))
                
                # التحليل في thread منفصل
                threading.Thread(target=self.analyze_image, args=(filename,), daemon=True).start()
                
            except Exception as e:
                messagebox.showerror("خطأ", f"فشل تحميل الصورة: {str(e)}")
    
    def analyze_image(self, image_path):
        """تحليل الصورة"""
        try:
            result = ai_processor.detect_faces_advanced(image_path)
            
            if 'error' in result:
                result_text = f"❌ {result['error']}"
            else:
                result_text = "👁️ نتائج تحليل الصورة:\n\n"
                result_text += f"   • عدد الوجوه المكتشفة: {result.get('faces_count', 0)}\n"
                result_text += f"   • حجم الصورة: {result.get('image_size', 'غير معروف')}\n"
                result_text += f"   • الحالة: {result.get('message', 'تم التحليل بنجاح')}\n"
            
            self.after(0, lambda: self.display_vision_results(result_text))
            
        except Exception as e:
            self.after(0, lambda: self.display_vision_results(f"❌ خطأ في التحليل: {str(e)}"))
    
    def display_vision_results(self, results):
        """عرض نتائج تحليل الصورة"""
        self.vision_results.configure(state="normal")
        self.vision_results.delete("1.0", "end")
        self.vision_results.insert("1.0", results)
        self.vision_results.configure(state="disabled")
    
    def toggle_recording(self):
        """تبديل حالة التسجيل"""
        # هذه وظيفة تجريبية - تحتاج لتطوير
        messagebox.showinfo("معلومة", "هذه الوظيفة قيد التطوير. استخدم رفع الملفات الصوتية.")
    
    def upload_audio_file(self):
        """رفع ملف صوتي"""
        filename = filedialog.askopenfilename(
            filetypes=[
                ("Audio files", "*.wav *.mp3 *.m4a *.ogg"),
                ("All files", "*.*")
            ]
        )
        
        if filename:
            threading.Thread(target=self.convert_speech, args=(filename,), daemon=True).start()
    
    def convert_speech(self, audio_path):
        """تحويل الصوت إلى نص"""
        try:
            result = ai_processor.speech_to_text_advanced(audio_path)
            
            if 'error' in result:
                result_text = f"❌ {result['error']}"
            else:
                result_text = "🎤 نتائج تحويل الصوت:\n\n"
                result_text += f"   • النص: {result.get('text', '')}\n"
                result_text += f"   • اللغة: {result.get('language', 'غير معروفة')}\n"
                result_text += f"   • المدة: {result.get('duration', 'غير معروفة')}\n"
            
            self.after(0, lambda: self.display_speech_results(result_text))
            
        except Exception as e:
            self.after(0, lambda: self.display_speech_results(f"❌ خطأ في التحويل: {str(e)}"))
    
    def display_speech_results(self, results):
        """عرض نتائج تحويل الصوت"""
        self.speech_results.configure(state="normal")
        self.speech_results.delete("1.0", "end")
        self.speech_results.insert("1.0", results)
        self.speech_results.configure(state="disabled")

def run_gui():
    """تشغيل الواجهة الرسومية"""
    app = ModernAIApp()
    app.mainloop()

if __name__ == "__main__":
    run_gui()