# Hunter Pro CRM - Enhanced Edition
# النسخة المطورة والقوية مع ميزات متقدمة

## 🚀 المميزات الجديدة والتحسينات

### 1. **ذكاء اصطناعي متقدم مع نماذج متعددة مجانية** 🤖
- **Ollama** (محلي مجاني): Llama 3, Mistral
- **Groq** (API مجاني سريع): Llama 3 70B, Mixtral 8x7B  
- **Google Gemini Flash** (مجاني): أحدث نموذج من Google
- **OpenAI** (كبديل مدفوع): GPT-3.5, GPT-4
- **التوجيه الذكي** بين النماذج حسب نوع المهمة
- **التخزين المؤقت** للاستجابات السريعة
- **البث المباشر** للاستجابات الطويلة

### 2. **تكامل واتساب متطور** 📱
- **أربعة أوضاع**: Selenium, Twilio, Webhook, Local
- **إرسال رسائل فردية وجماعية** مع تأخير قابل للتخصيص
- **دعم الوسائط**: صور، مستندات، صوت، فيديو
- **القوالب الجاهزة** (Templates) للرسائل المتكررة
- **تتبع حالة الرسائل**: مرسل، مستلم، مقروء
- **إدارة جهات الاتصال** وبيانات المحادثات

### 3. **إدارة إعلانات Facebook ذكية** 📊
- **8 استراتيجيات Unicorn**:
  1. النانو إنفلوينسر
  2. مصنع المحتوى المستخدم  
  3. الخطافات الفيروسية
  4. تضخيم المشكلة
  5. الندرة الحقيقية
  6. الإثبات الاجتماعي
  7. تحسين البكسل
  8. سلم إعادة الاستهداف
- **توثيق Facebook متقدم** بطرق متعددة
- **إنشاء إعلانات ذكية** بالذكاء الاصطناعي
- **تحسين تلقائي** بناءً على الأداء

### 4. **التعلم الذاتي المتقدم** 📚
- **تعلم من المحادثات** الناجحة والفاشلة
- **تحليل أداء الإعلانات** واستخراج الأنماط
- **تتبع تحويلات العملاء** وسلوكهم
- **توليد التوصيات** التلقائية
- **تحسين مستمر** للنظام

### 5. **دعم جميع المنصات** 🖥️📱
- **أنظمة التشغيل**: Windows, macOS, Linux
- **أنواع الأجهزة**: Desktop, Mobile, Server, Cloud
- **منصات التطوير**: Docker, Raspberry Pi, Replit
- **توافق كامل** مع جميع البيئات

### 6. **خدمات مجانية متعددة** 💰
- **البريد الإلكتروني**: Gmail SMTP
- **الرسائل القصيرة**: Vonage API مجاني
- **البحث**: DuckDuckGo مجاني
- **التخزين المؤقت**: Redis (اختياري)
- **قاعدة البيانات**: SQLite + PostgreSQL

### 7. **أمان متقدم** 🔒
- **تشفير كامل** للبيانات الحساسة
- **مصادقة متعددة المستويات** OAuth2
- **حماية من الهجمات** (XSS, CSRF, SQL Injection)
- **معدل محدود** للطلبات (Rate Limiting)
- **تسجيل شامل** لجميع العمليات

## 🛠️ متطلبات التثبيت

```bash
# 1. استنساخ المشروع
git clone https://github.com/YourUsername/hunter-pro-enhanced.git
cd hunter-pro-enhanced

# 2. تثبيت المتطلبات
pip install -r requirements.txt

# 3. إعداد متغيرات البيئة
cp .env.example .env
# قم بتحرير .env وإضافة مفاتيح API

# 4. تشغيل النظام
python main.py
```

## ⚙️ إعداد متغيرات البيئة

```bash
# ======= AI Services =======
# Ollama (محلي مجاني)
USE_OLLAMA=true
OLLAMA_BASE_URL=http://localhost:11434

# Groq (مجاني سريع)
USE_GROQ=true
GROQ_API_KEY=your_groq_api_key_here

# Google Gemini (مجاني)
USE_GEMINI=true
GOOGLE_API_KEY=your_google_api_key_here

# OpenAI (مدفوع)
USE_OPENAI=false
OPENAI_API_KEY=your_openai_key_here

# ======= WhatsApp Integration =======
WHATSAPP_MODE=selenium  # أو twilio أو webhook أو local

# Selenium Mode
WHATSAPP_HEADLESS=false
WHATSAPP_USER_DATA_DIR=./whatsapp_session

# Twilio Mode
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_WHATSAPP_NUMBER=+14155238886

# Webhook Mode (WhatsApp Business API)
WHATSAPP_ACCESS_TOKEN=your_facebook_access_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_WEBHOOK_URL=https://yoursite.com/webhook/whatsapp

# ======= Facebook Ads =======
FACEBOOK_APP_ID=your_facebook_app_id
FACEBOOK_APP_SECRET=your_facebook_app_secret
FACEBOOK_ACCESS_TOKEN=your_facebook_access_token

# ======= Database =======
USE_SQLITE=true
SQLITE_DB_PATH=./data/hunter_pro.db
DATABASE_URL=sqlite:///./data/hunter_pro.db

# PostgreSQL (اختياري)
# DATABASE_URL=postgresql://user:password@localhost/hunter_pro

# ======= Email Service =======
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_app_password

# ======= SMS Service =======
VONAGE_API_KEY=your_vonage_key
VONAGE_API_SECRET=your_vonage_secret
VONAGE_FROM_NUMBER=Hunter Pro

# ======= Security =======
SECRET_KEY=your_super_secret_key_here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ======= Redis (اختياري) =======
REDIS_URL=redis://localhost:6379
USE_REDIS=false

# ======= System =======
DEBUG=false
LOG_LEVEL=INFO
PORT=5000
HOST=0.0.0.0
```

## 🚀 طرق التشغيل

### 1. **تشغيل محلي**
```bash
python main.py
```

### 2. **تشغيل مع Docker**
```bash
docker-compose up -d
```

### 3. **تشغيل على Replit**
```bash
# ارفع المشروع على Replit
# اضبط متغيرات البيئة في Secrets
# اضغط Run
```

### 4. **تشغيل على VPS**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip git
git clone https://github.com/YourUsername/hunter-pro-enhanced.git
cd hunter-pro-enhanced
pip3 install -r requirements.txt
nohup python3 main.py &
```

## 📱 الوصول للنظام

- **الصفحة الرئيسية**: http://localhost:5000
- **تطبيق الموبايل**: http://localhost:5000/mobile
- **لوحة التحكم**: http://localhost:5000/dashboard
- **وثائق API**: http://localhost:5000/docs
- **فحص الحالة**: http://localhost:5000/api/health

## 🎯 كيفية الاستخدام

### 1. **إعداد الذكاء الاصطناعي**

**Ollama (محلي مجاني):**
```bash
# تثبيت Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# تحميل النماذج
ollama pull llama3:8b
ollama pull mistral:7b

# تشغيل الخدمة
ollama serve
```

**Groq (مجاني سريع):**
1. سجل في https://console.groq.com/
2. احصل على API Key مجاني
3. ضع المفتاح في `GROQ_API_KEY`

**Google Gemini (مجاني):**
1. اذهب إلى https://aistudio.google.com/
2. احصل على API Key مجاني
3. ضع المفتاح في `GOOGLE_API_KEY`

### 2. **إعداد واتساب**

**وضع Selenium (مجاني ولكن يحتاج Chrome):**
```bash
# تثبيت Chrome Driver
sudo apt install chromium-chromedriver  # Linux
# أو تحميل من https://chromedriver.chromium.org/

# ضبط الإعدادات
WHATSAPP_MODE=selenium
WHATSAPP_HEADLESS=false  # للمرة الأولى لمسح QR
```

**وضع Twilio (سهل ومدفوع):**
```bash
# التسجيل في Twilio وإعداد WhatsApp
WHATSAPP_MODE=twilio
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
```

### 3. **إعداد Facebook Ads**

```bash
# إنشاء تطبيق Facebook
1. اذهب إلى https://developers.facebook.com/
2. أنشئ تطبيق جديد
3. أضف منتج "Marketing API"
4. احصل على App ID و App Secret

FACEBOOK_APP_ID=your_app_id
FACEBOOK_APP_SECRET=your_app_secret
```

## 📊 API Examples

### **1. محادثة مع الذكاء الاصطناعي**
```bash
curl -X POST http://localhost:5000/api/chat/enhanced \
  -H "Content-Type: application/json" \
  -d '{
    "message": "اكتب لي محتوى إعلاني لمنتج جديد",
    "context": {"product": "ساعة ذكية"}
  }'
```

### **2. إرسال رسالة واتساب**
```bash
curl -X POST http://localhost:5000/api/whatsapp/send \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "+201001234567",
    "message": "مرحباً! لديك عرض خاص"
  }'
```

### **3. إرسال رسائل جماعية**
```bash
curl -X POST http://localhost:5000/api/whatsapp/send-bulk \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"phone": "+201001234567", "message": "رسالة 1"},
      {"phone": "+201009876543", "message": "رسالة 2"}
    ],
    "delay": 2,
    "mode": "selenium"
  }'
```

### **4. إنشاء إعلان ذكي**
```bash
curl -X POST http://localhost:5000/api/ads/create-smart \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "ساعة ذكية",
    "product_description": "أحدث ساعة ذكية في السوق",
    "strategy": "viral_hooks",
    "platform": "facebook",
    "budget": 500,
    "objective": "CONVERSIONS"
  }'
```

### **5. فحص حالة النظام**
```bash
curl http://localhost:5000/api/system/status
```

## 📈 الميزات المتقدمة

### **1. التعلم الذاتي**
- النظام يتعلم من كل محادثة ناجحة
- يحسن الإعلانات بناءً على الأداء
- يقترح تحسينات تلقائية

### **2. التكامل مع الخدمات الخارجية**
- **Google Sheets** للبيانات
- **Zapier** للأتمتة
- **Webhook** للتكاملات المخصصة
- **REST API** كامل للتطبيقات الخارجية

### **3. الأمان والحماية**
- تشفير البيانات الحساسة
- مصادقة متعددة المستويات
- حماية من الهجمات الشائعة
- تسجيل كامل للعمليات

### **4. التحليلات والتقارير**
- لوحة تحكم شاملة
- إحصائيات مفصلة لكل الخدمات
- تقارير الأداء التلقائية
- رسوم بيانية تفاعلية

## 🔧 استكشاف الأخطاء

### **مشاكل شائعة:**

**1. الذكاء الاصطناعي لا يعمل:**
```bash
# تأكد من تشغيل Ollama
ollama serve
curl http://localhost:11434/api/tags

# فحص مفاتيح API
echo $GROQ_API_KEY
echo $GOOGLE_API_KEY
```

**2. واتساب لا يرسل:**
```bash
# فحص Chrome Driver
which chromedriver
chromium-browser --version

# فحص الجلسة
ls -la ./whatsapp_session/
```

**3. Facebook API لا يعمل:**
```bash
# فحص صحة المفاتيح
curl "https://graph.facebook.com/me?access_token=YOUR_TOKEN"
```

## 📞 الدعم والمساعدة

- 📧 **البريد الإلكتروني**: support@hunterpro.com
- 💬 **واتساب**: +201001234567
- 🌐 **الموقع**: https://hunterpro.com
- 📚 **الوثائق**: http://localhost:5000/docs
- 🐛 **تقرير أخطاء**: GitHub Issues

## 📝 المساهمة في التطوير

```bash
# فورك المشروع
git clone https://github.com/YourUsername/hunter-pro-enhanced.git

# إنشاء فرع جديد
git checkout -b feature/new-feature

# إجراء التغييرات والاختبارات
# ...

# رفع التغييرات
git add .
git commit -m "Add new feature"
git push origin feature/new-feature

# إنشاء Pull Request
```

## 📄 الترخيص

هذا المشروع مرخص تحت MIT License - انظر ملف [LICENSE](LICENSE) للتفاصيل.

## 🌟 شكر خاص

- **Ollama** - للنماذج المحلية المجانية
- **Groq** - للAPI السريع المجاني
- **Google** - لنموذج Gemini المجاني
- **Twilio** - لخدمات الاتصالات
- **Facebook** - لـ Marketing API

---

**🚀 Hunter Pro CRM Enhanced - النسخة الأقوى والأكثر تطوراً**

**جاهز للإنتاج | مفتوح المصدر | دعم كامل**