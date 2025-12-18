// ملف الجافاسكريبت الرئيسي - الإصدار العملي
class SmartAssistant {
    constructor() {
        this.conversationHistory = [];
        this.isRecording = false;
        this.initializeEventListeners();
        this.showNotification('🚀 النظام جاهز! جرب المحادثة أو تحليل النص', 'success');
    }

    initializeEventListeners() {
        // أحداث التبويبات
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.switchTab(e.target.dataset.tab);
            });
        });

        // أحداث المحادثة
        document.getElementById('messageInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });

        document.getElementById('quickChatInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.quickChat();
            }
        });

        // أحداث تحميل الصور
        const uploadArea = document.getElementById('uploadArea');
        const imageUpload = document.getElementById('imageUpload');
        
        uploadArea.addEventListener('click', () => imageUpload.click());
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.style.background = '#e3f2fd';
            uploadArea.style.borderColor = '#3498db';
        });
        uploadArea.addEventListener('dragleave', () => {
            uploadArea.style.background = '#f8f9fa';
            uploadArea.style.borderColor = '#3498db';
        });
        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.style.background = '#f8f9fa';
            uploadArea.style.borderColor = '#3498db';
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                this.handleImageUpload(files[0]);
            }
        });

        imageUpload.addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                this.handleImageUpload(e.target.files[0]);
            }
        });

        // تحميل الإحصائيات أول مرة
        this.loadSystemStats();
    }

    switchTab(tabName) {
        // إخفاء جميع التبويبات
        document.querySelectorAll('.tab-pane').forEach(tab => {
            tab.classList.remove('active');
        });
        
        // إلغاء تنشيط جميع الأزرار
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        
        // إظهار التبويب المحدد
        document.getElementById(tabName).classList.add('active');
        document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');

        // تحميل الإحصائيات عند فتح تبويب الإحصائيات
        if (tabName === 'stats') {
            this.loadSystemStats();
        }

        this.showNotification(`تم التبديل إلى ${this.getTabName(tabName)}`, 'info');
    }

    getTabName(tabId) {
        const names = {
            'chat': 'المحادثة الذكية',
            'analysis': 'تحليل النص',
            'vision': 'الرؤية الحاسوبية', 
            'stats': 'الإحصائيات'
        };
        return names[tabId] || tabId;
    }

    async sendMessage() {
        const input = document.getElementById('messageInput');
        const message = input.value.trim();
        
        if (!message) {
            this.showNotification('يرجى كتابة رسالة', 'warning');
            return;
        }

        // إضافة رسالة المستخدم
        this.addMessageToChat(message, 'user');
        input.value = '';

        // عرض مؤشر تحميل
        this.showLoading('chatMessages');

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: message
                })
            });

            const data = await response.json();

            if (data.success) {
                this.addMessageToChat(data.response, 'ai');
                this.conversationHistory = data.history || [];
            } else {
                throw new Error(data.error || 'حدث خطأ غير معروف');
            }

        } catch (error) {
            this.addMessageToChat('عذراً، حدث خطأ في الاتصال. يرجى المحاولة مرة أخرى.', 'error');
            console.error('Error:', error);
        } finally {
            this.hideLoading();
        }
    }

    addMessageToChat(message, sender) {
        const chatMessages = document.getElementById('chatMessages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        
        const content = document.createElement('div');
        content.className = 'message-content';

        if (sender === 'user') {
            avatar.innerHTML = '<i class="fas fa-user"></i>';
            content.innerHTML = `<strong>أنت:</strong> ${this.formatMessage(message)}`;
            messageDiv.classList.add('user-message');
        } else if (sender === 'ai') {
            avatar.innerHTML = '<i class="fas fa-robot"></i>';
            content.innerHTML = `<strong>المساعد:</strong> ${this.formatMessage(message)}`;
            messageDiv.classList.add('ai-message');
        } else {
            avatar.innerHTML = '<i class="fas fa-exclamation-triangle"></i>';
            content.innerHTML = `<strong>خطأ:</strong> ${message}`;
            messageDiv.classList.add('error-message');
        }

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(content);
        chatMessages.appendChild(messageDiv);

        // التمرير للأسفل
        chatMessages.scrollTop = chatMessages.scrollHeight;

        // تأثير الظهور
        messageDiv.style.animation = 'fadeIn 0.3s ease';
    }

    formatMessage(message) {
        // تحويل الأسطر الجديدة إلى <br>
        return message.replace(/\n/g, '<br>');
    }

    async analyzeText() {
        const textarea = document.getElementById('analysisText');
        const text = textarea.value.trim();
        
        if (!text) {
            this.showNotification('يرجى إدخال نص للتحليل', 'warning');
            return;
        }

        if (text.length < 5) {
            this.showNotification('النص قصير جداً. يرجى إدخال نص أطول', 'warning');
            return;
        }

        this.showLoading('analysisResults');

        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: text })
            });

            const data = await response.json();

            if (data.success) {
                this.displayAnalysisResults(data);
            } else {
                throw new Error(data.error || 'حدث خطأ في التحليل');
            }

        } catch (error) {
            this.showNotification('حدث خطأ في تحليل النص', 'error');
            console.error('Error:', error);
        } finally {
            this.hideLoading();
        }
    }

    async advancedAnalyzeText() {
        const textarea = document.getElementById('analysisText');
        const text = textarea.value.trim();
        
        if (!text) {
            this.showNotification('يرجى إدخال نص للتحليل المتقدم', 'warning');
            return;
        }

        this.showLoading('analysisResults');

        try {
            const response = await fetch('/api/advanced_analysis', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: text })
            });

            const data = await response.json();

            if (data.success) {
                this.displayAdvancedAnalysis(data);
            } else {
                throw new Error(data.error || 'حدث خطأ في التحليل المتقدم');
            }

        } catch (error) {
            this.showNotification('حدث خطأ في التحليل المتقدم', 'error');
            console.error('Error:', error);
        } finally {
            this.hideLoading();
        }
    }

    displayAnalysisResults(data) {
        const resultsContainer = document.getElementById('analysisResults');
        const sentiment = data.sentiment;

        if (sentiment.error) {
            resultsContainer.innerHTML = `
                <div class="result-card" style="border-left-color: #e74c3c;">
                    <h4><i class="fas fa-exclamation-triangle"></i> خطأ في التحليل</h4>
                    <p>${sentiment.error}</p>
                    ${sentiment.suggestion ? `<p><small>${sentiment.suggestion}</small></p>` : ''}
                </div>
            `;
            return;
        }

        let html = `
            <div class="result-card">
                <h4><i class="fas fa-chart-pie"></i> نتائج تحليل النص</h4>
                
                <div class="stats-grid">
                    <div class="stat-item">
                        <span class="stat-value">${sentiment.sentiment || 'غير محدد'}</span>
                        <span class="stat-label">الحالة الشعورية</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">${sentiment.confidence || 'غير محدد'}</span>
                        <span class="stat-label">مستوى الثقة</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">${sentiment.words || 0}</span>
                        <span class="stat-label">عدد الكلمات</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">${sentiment.length || 0}</span>
                        <span class="stat-label">عدد الأحرف</span>
                    </div>
                </div>

                <div style="margin-top: 20px;">
                    <h5><i class="fas fa-smile"></i> المشاعر المكتشفة:</h5>
                    <p>${sentiment.emotions ? sentiment.emotions.join(' • ') : 'غير محدد'}</p>
                </div>

                ${sentiment.analysis_details ? `
                <div style="margin-top: 15px; background: #f8f9fa; padding: 10px; border-radius: 8px;">
                    <small>${sentiment.analysis_details}</small>
                </div>
                ` : ''}
            </div>
        `;

        resultsContainer.innerHTML = html;
        this.showNotification('تم تحليل النص بنجاح', 'success');
    }
    displayAdvancedAnalysis(data) {
        const resultsContainer = document.getElementById('analysisResults');
        const advanced = data.advanced_analysis;
        const summary = data.summary;

        let html = `
            <div class="result-card">
                <h4><i class="fas fa-chart-line"></i> تحليل متقدم للنص</h4>
                
                <div class="stats-grid">
                    <div class="stat-item">
                        <span class="stat-value">${advanced.readability_score || 'غير محدد'}</span>
                        <span class="stat-label">سهولة القراءة</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">${advanced.language_complexity || 'غير محدد'}</span>
                        <span class="stat-label">مستوى التعقيد</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">${advanced.basic_analysis?.words_count || 0}</span>
                        <span class="stat-label">الكلمات</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">${advanced.basic_analysis?.reading_time || 'غير محدد'}</span>
                        <span class="stat-label">وقت القراءة</span>
                    </div>
                </div>

                <div style="margin-top: 20px;">
                    <h5><i class="fas fa-key"></i> الكلمات المفتاحية:</h5>
                    <p>${advanced.top_keywords ? advanced.top_keywords.join(' • ') : 'غير محدد'}</p>
                </div>

                <div style="margin-top: 15px;">
                    <h5><i class="fas fa-smile"></i> تحليل المشاعر:</h5>
                    <p>${advanced.sentiment_analysis?.sentiment || 'غير محدد'} (${advanced.sentiment_analysis?.confidence || 'غير محدد'})</p>
                </div>
            </div>

            <div class="result-card">
                <h4><i class="fas fa-file-contract"></i> ملخص النص</h4>
                <p style="background: #f8f9fa; padding: 15px; border-radius: 8px; line-height: 1.6;">
                    ${summary.summary || 'تعذر إنشاء الملخص'}
                </p>
                <p><small><i class="fas fa-chart-bar"></i> تم تقليل النص بنسبة ${summary.reduction_rate || '0%'}</small></p>
            </div>
        `;

        resultsContainer.innerHTML = html;
        this.showNotification('تم التحليل المتقدم بنجاح', 'success');
    }

    handleImageUpload(file) {
        if (!file.type.startsWith('image/')) {
            this.showNotification('يرجى اختيار ملف صورة فقط (JPG, PNG, JPEG)', 'warning');
            return;
        }

        if (file.size > 10 * 1024 * 1024) { // 10MB
            this.showNotification('حجم الصورة كبير جداً. يرجى اختيار صورة أصغر من 10MB', 'warning');
            return;
        }

        // عرض معاينة الصورة
        const reader = new FileReader();
        reader.onload = (e) => {
            document.getElementById('uploadArea').innerHTML = `
                <img src="${e.target.result}" style="max-width: 100%; max-height: 200px; border-radius: 10px;">
                <p>جاري تحليل الصورة...</p>
                <small>${file.name}</small>
            `;
        };
        reader.readAsDataURL(file);

        this.analyzeImage(file);
    }

    async analyzeImage(file) {
        const formData = new FormData();
        formData.append('image', file);

        this.showLoading('visionResults');

        try {
            const response = await fetch('/api/detect_faces', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (data.success) {
                this.displayVisionResults(data.result);
            } else {
                throw new Error(data.error || 'حدث خطأ في تحليل الصورة');
            }

        } catch (error) {
            this.showNotification('حدث خطأ في تحليل الصورة', 'error');
            console.error('Error:', error);
        } finally {
            this.hideLoading();
        }
    }

    displayVisionResults(result) {
        const resultsContainer = document.getElementById('visionResults');
        
        if (result.error) {
            resultsContainer.innerHTML = `
                <div class="result-card" style="border-left-color: #e74c3c;">
                    <h4><i class="fas fa-exclamation-triangle"></i> خطأ في التحليل</h4>
                    <p>${result.error}</p>
                    ${result.suggestion ? `<p><small>${result.suggestion}</small></p>` : ''}
                </div>
            `;
            return;
        }

        let html = `
            <div class="result-card">
                <h4><i class="fas fa-camera"></i> نتائج تحليل الصورة</h4>
                
                <div class="stats-grid">
                    <div class="stat-item">
                        <span class="stat-value">${result.faces_count || 0}</span>
                        <span class="stat-label">عدد الوجوه</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">${result.image_size || 'غير معروف'}</span>
                        <span class="stat-label">حجم الصورة</span>
                    </div>
                </div>

                <div style="margin-top: 20px;">
                    <h5><i class="fas fa-info-circle"></i> معلومات التحليل:</h5>
                    <p>${result.message || 'تم التحليل بنجاح'}</p>
                    ${result.details ? `<p><small>${result.details}</small></p>` : ''}
                </div>
        `;

        if (result.processed_image) {
            html += `
                <div style="margin-top: 15px;">
                    <h5><i class="fas fa-image"></i> الصورة المعالجة:</h5>
                    <img src="${result.processed_image}?t=${new Date().getTime()}" class="processed-image" alt="الصورة المعالجة" style="max-width: 100%; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.2);">
                </div>
            `;
        }

        if (result.simulation) {
            html += `
                <div class="demo-note">
                    <i class="fas fa-flask"></i>
                    <strong>وضع المحاكاة:</strong> ${result.note || 'هذه نتيجة تجريبية'}
                    ${result.suggestion ? `<br><small>${result.suggestion}</small>` : ''}
                </div>
            `;
        }

        html += `</div>`;
        resultsContainer.innerHTML = html;
        this.showNotification('تم تحليل الصورة بنجاح', 'success');
    }

    async loadSystemStats() {
        try {
            const response = await fetch('/api/stats');
            const data = await response.json();

            if (data.success) {
                this.displayStats(data.stats);
            } else {
                throw new Error(data.error || 'حدث خطأ في تحميل الإحصائيات');
            }

        } catch (error) {
            console.error('Error loading stats:', error);
            this.showNotification('حدث خطأ في تحميل الإحصائيات', 'error');
        }
    }

    displayStats(stats) {
        const statsGrid = document.getElementById('statsGrid');
        statsGrid.innerHTML = `
            <div class="stat-card">
                <h4>⏰ مدة التشغيل</h4>
                <p class="stat-value">${stats.uptime}</p>
                <span class="stat-label">منذ بداية التشغيل</span>
            </div>
            <div class="stat-card">
                <h4>💬 المحادثات</h4>
                <p class="stat-value">${stats.total_chats}</p>
                <span class="stat-label">محادثة</span>
            </div>
            <div class="stat-card">
                <h4>📊 التحليلات</h4>
                <p class="stat-value">${stats.total_analysis}</p>
                <span class="stat-label">تحليل نصي</span>
            </div>
            <div class="stat-card">
                <h4>🖼️ الصور</h4>
                <p class="stat-value">${stats.total_images}</p>
                <span class="stat-label">صورة محللة</span>
            </div>
            <div class="stat-card">
                <h4>🔧 الحالة</h4>
                <p class="stat-value">${stats.system_status}</p>
                <span class="stat-label">حالة النظام</span>
            </div>
            <div class="stat-card">
                <h4>📦 الإصدار</h4>
                <p class="stat-value">${stats.version}</p>
                <span class="stat-label">إصدار النظام</span>
            </div>
        `;
    }

    async quickChat() {
        const input = document.getElementById('quickChatInput');
        const message = input.value.trim();
        
        if (!message) {
            this.showNotification('يرجى كتابة سؤال عن النظام', 'warning');
            return;
        }

        const responseArea = document.getElementById('quickChatResponse');
        responseArea.innerHTML = '<div class="loading">جاري المعالجة...</div>';

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: message
                })
            });

            const data = await response.json();

            if (data.success) {
                responseArea.innerHTML = `
                    <div class="result-card">
                        <h5><i class="fas fa-robot"></i> رد المساعد:</h5>
                        <p>${data.response.replace(/\n/g, '<br>')}</p>
                    </div>
                `;
            } else {
                throw new Error(data.error);
            }

        } catch (error) {
            responseArea.innerHTML = `
                <div class="result-card" style="border-left-color: #e74c3c;">
                    <h5><i class="fas fa-exclamation-triangle"></i> خطأ:</h5>
                    <p>حدث خطأ في المعالجة</p>
                </div>
            `;
        }

        input.value = '';
    }

    async loadSystemInfo() {
        const systemInfo = document.getElementById('systemInfo');
        systemInfo.innerHTML = '<div class="loading">جاري تحميل معلومات النظام...</div>';

        try {
            const response = await fetch('/api/system_info');
            const data = await response.json();

            if (data.success) {
                const info = data.system_info;
                systemInfo.innerHTML = `
                    <div style="margin-top: 15px;">
                        <div class="stats-grid">
                            <div class="stat-item">
                                <span class="stat-value">${info.python_version}</span>
                                <span class="stat-label">إصدار Python</span>
                            </div>
                            <div class="stat-item">
                                <span class="stat-value">${info.platform}</span>
                                <span class="stat-label">النظام</span>
                            </div>
                            <div class="stat-item">
                                <span class="stat-value">${info.memory_usage}</span>
                                <span class="stat-label">استخدام الذاكرة</span>
                            </div>
                            <div class="stat-item">
                                <span class="stat-value">${info.cpu_cores}</span>
                                <span class="stat-label">نوى المعالج</span>
                            </div>
                        </div>
                    </div>
                `;
            } else {
                throw new Error(data.error);
            }

        } catch (error) {
            systemInfo.innerHTML = `
                <div style="color: #e74c3c; margin-top: 10px;">
                    <i class="fas fa-exclamation-triangle"></i> تعذر تحميل معلومات النظام
                </div>
            `;
        }
    }

    clearChat() {
        const chatMessages = document.getElementById('chatMessages');
        chatMessages.innerHTML = `
            <div class="message ai-message">
                <div class="message-avatar">
                    <i class="fas fa-robot"></i>
                </div>
                <div class="message-content">
                    <strong>المساعد:</strong> أهلاً بك! 🤖 أنا المساعد الذكي المتكامل. يمكنني مساعدتك في:<br>
                    • تحليل النصوص والمشاعر 📊<br>
                    • كشف الوجوه في الصور 📸<br>
                    • محادثات ذكية 💬<br>
                    • إحصائيات النظام 📈<br><br>
                    كيف يمكنني مساعدتك اليوم؟
                </div>
            </div>
        `;
        this.conversationHistory = [];
        this.showNotification('تم مسح المحادثة', 'info');
    }

    async exportChat() {
        if (this.conversationHistory.length === 0) {
            this.showNotification('لا توجد محادثة لتصديرها', 'warning');
            return;
        }

        try {
            const response = await fetch('/api/export_chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    conversation: this.conversationHistory
                })
            });

            const data = await response.json();

            if (data.success) {
                // إنشاء ملف وتنزيله
                const blob = new Blob([data.chat_text], { type: 'text/plain;charset=utf-8' });
                const url = URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = data.filename;
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                URL.revokeObjectURL(url);
                
                this.showNotification('تم تصدير المحادثة بنجاح', 'success');
            } else {
                throw new Error(data.error);
            }

        } catch (error) {
            this.showNotification('حدث خطأ في تصدير المحادثة', 'error');
        }
    }

    clearAnalysisText() {
        document.getElementById('analysisText').value = '';
        document.getElementById('analysisResults').innerHTML = '';
        this.showNotification('تم مسح النص والنتائج', 'info');
    }

    showLoading(containerId) {
        const container = document.getElementById(containerId);
        const loader = document.createElement('div');
        loader.className = 'loading';
        loader.innerHTML = `
            <div style="text-align: center; padding: 20px;">
                <i class="fas fa-spinner fa-spin" style="font-size: 24px; color: #3498db;"></i>
                <p>جاري المعالجة...</p>
            </div>
        `;
        container.appendChild(loader);
    }

    hideLoading() {
        document.querySelectorAll('.loading').forEach(loader => {
            loader.remove();
        });
    }

    showNotification(message, type = 'info') {
        // إنشاء عنصر الإشعار
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <i class="fas fa-${this.getNotificationIcon(type)}"></i>
                <span>${message}</span>
            </div>
        `;

        // إضافة الأنماط
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${this.getNotificationColor(type)};
            color: white;
            padding: 15px 20px;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            z-index: 1000;
            animation: slideInRight 0.3s ease;
            max-width: 400px;
            font-size: 14px;
        `;

        document.body.appendChild(notification);

        // إزالة الإشعار بعد 4 ثوان
        setTimeout(() => {
            notification.style.animation = 'slideOutRight 0.3s ease';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }, 4000);
    }

    getNotificationIcon(type) {
        const icons = {
            'success': 'check-circle',
            'error': 'exclamation-circle',
            'warning': 'exclamation-triangle',
            'info': 'info-circle'
        };
        return icons[type] || 'info-circle';
    }

    getNotificationColor(type) {
        const colors = {
            'success': '#27ae60',
            'error': '#e74c3c',
            'warning': '#f39c12',
            'info': '#3498db'
        };
        return colors[type] || '#3498db';
    }
}

// إضافة أنيميشن CSS مخصصة
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .error-message .message-content {
        background: #ffeaa7 !important;
        color: #2d3436 !important;
        border: 1px solid #fdcb6e;
    }
    
    .loading {
        text-align: center;
        padding: 20px;
        color: #3498db;
        font-style: italic;
    }
    
    .notification-content {
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    .processed-image {
        max-width: 100%;
        border-radius: 10px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        margin: 10px 0;
    }
`;
document.head.appendChild(style);

// الدوال العامة للاستدعاء من HTML
function sendMessage() {
    window.smartAssistant.sendMessage();
}

function analyzeText() {
    window.smartAssistant.analyzeText();
}

function advancedAnalyzeText() {
    window.smartAssistant.advancedAnalyzeText();
}

function clearAnalysisText() {
    window.smartAssistant.clearAnalysisText();
}

function handleImageUpload(file) {
    window.smartAssistant.handleImageUpload(file);
}

function quickChat() {
    window.smartAssistant.quickChat();
}

function clearChat() {
    window.smartAssistant.clearChat();
}

function exportChat() {
    window.smartAssistant.exportChat();
}

function loadSystemInfo() {
    window.smartAssistant.loadSystemInfo();
}

// تهيئة التطبيق عند تحميل الصفحة
document.addEventListener('DOMContentLoaded', function() {
    window.smartAssistant = new SmartAssistant();
    
    // إظهار رسالة ترحيب
    setTimeout(() => {
        window.smartAssistant.showNotification('🔧 النظام جاهز! جرب المحادثة أو تحليل النص', 'success');
    }, 1000);
});