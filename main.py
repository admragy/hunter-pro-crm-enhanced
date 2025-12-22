"""
Hunter Pro CRM - Enhanced Version with Advanced Features
نظام Hunter Pro CRM المطور - النسخة المحسّنة والقوية
"""

import os
import asyncio
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from fastapi import FastAPI, Request, HTTPException, Depends, BackgroundTasks
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.security import HTTPBearer
from pydantic import BaseModel

# ====== Enhanced Imports ======
from app.core.config import settings
from app.core.database import database_manager
from app.core.security import security_manager

# ====== Service Imports ======
from app.services.advanced_ai_service import advanced_ai_service
from app.services.whatsapp_integration_service import whatsapp_service
from app.services.smart_facebook_auth_service import smart_facebook_auth_service
from app.services.smart_ads_management_service import smart_ads_service
from app.services.advanced_learning_service import advanced_learning_service
from app.core.platform_compatibility import platform_service

# ====== Router Imports ======
from app.api.routes.enhanced_crm import enhanced_crm_router
from app.api.routes.whatsapp_routes import whatsapp_router
from app.api.routes.facebook_routes import facebook_router
from app.api.routes.smart_ads_routes import smart_ads_router
from app.api.routes.ai_routes import ai_router
from app.api.routes.notion_integration import notion_router

# ====== تهيئة التطبيق ======
app = FastAPI(
    title="Hunter Pro CRM - Enhanced Edition",
    description="نظام Hunter Pro CRM المطور - النسخة المحسّنة والقوية مع ذكاء اصطناعي متقدم وتكامل شامل",
    version="6.0.0-Enhanced",
    docs_url="/docs",
    redoc_url="/redoc"
)

# ====== CORS Configuration ======
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ====== Static Files & Templates ======
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# ====== Security ======
security = HTTPBearer()

# ====== Include Routers ======
app.include_router(enhanced_crm_router)
app.include_router(whatsapp_router)
app.include_router(facebook_router)
app.include_router(smart_ads_router)
app.include_router(ai_router)
app.include_router(notion_router)

# ====== Models ======
class SystemStatus(BaseModel):
    """نموذج حالة النظام"""
    status: str
    version: str
    platform: Dict[str, Any]
    services: Dict[str, bool]
    features: List[str]
    ai_models: Dict[str, bool]

class ChatMessage(BaseModel):
    """نموذج رسالة المحادثة"""
    message: str
    user_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None

class BulkWhatsAppMessage(BaseModel):
    """نموذج الرسائل الجماعية لواتساب"""
    messages: List[Dict[str, str]]
    delay: Optional[int] = 1
    mode: Optional[str] = "selenium"

class SmartAdRequest(BaseModel):
    """نموذج طلب إنشاء إعلان ذكي"""
    product_name: str
    product_description: str
    strategy: str
    platform: str = "facebook"
    budget: int
    target_audience: Optional[Dict[str, Any]] = None
    objective: Optional[str] = "CONVERSIONS"

# ====== Main Routes ======

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """الصفحة الرئيسية المطورة"""
    system_info = platform_service.get_system_info()
    ai_status = await advanced_ai_service.test_models()
    
    return templates.TemplateResponse("enhanced_dashboard.html", {
        "request": request,
        "system_info": system_info,
        "ai_status": ai_status,
        "features": [
            "🤖 ذكاء اصطناعي متقدم مع نماذج متعددة",
            "📱 تكامل واتساب متطور (Selenium + Twilio + Webhook)",
            "📊 إدارة إعلانات ذكية مع 8 استراتيجيات Unicorn",
            "🔐 توثيق Facebook متقدم بطرق متعددة",
            "📚 تعلم ذاتي متقدم من البيانات",
            "🖥️ دعم جميع المنصات والأجهزة",
            "🔗 تكاملات خارجية شاملة",
            "💰 خدمات مجانية متعددة",
            "🔒 أمان متقدم وتشفير كامل",
            "📈 تحليلات وتقارير ذكية"
        ]
    })

@app.get("/mobile", response_class=HTMLResponse)
async def mobile_app(request: Request):
    """تطبيق الموبايل المطور"""
    return templates.TemplateResponse("enhanced_mobile.html", {"request": request})

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    """لوحة التحكم الشاملة"""
    return templates.TemplateResponse("enhanced_dashboard.html", {"request": request})

@app.get("/manifest.json")
async def manifest():
    """PWA Manifest"""
    return {
        "name": "Hunter Pro CRM Enhanced",
        "short_name": "Hunter Pro",
        "description": "نظام Hunter Pro CRM المطور",
        "start_url": "/",
        "display": "standalone",
        "theme_color": "#4F46E5",
        "background_color": "#FFFFFF",
        "icons": [
            {
                "src": "/static/icons/icon-192.png",
                "sizes": "192x192",
                "type": "image/png"
            },
            {
                "src": "/static/icons/icon-512.png",
                "sizes": "512x512",
                "type": "image/png"
            }
        ]
    }

# ====== Enhanced API Routes ======

@app.post("/api/chat/enhanced")
async def enhanced_chat(message: ChatMessage):
    """محادثة ذكية متطورة"""
    try:
        # تحليل الرسالة وتحديد النموذج المناسب
        response = await advanced_ai_service.generate(
            prompt=message.message,
            system_prompt="أنت مساعد ذكي متطور في Hunter Pro CRM. تساعد في المبيعات والتسويق وإدارة العملاء.",
            context=message.context or {},
            user_id=message.user_id
        )
        
        # تعلم من المحادثة
        await advanced_learning_service.learn_from_conversation(
            user_message=message.message,
            ai_response=response.get("content", ""),
            success=True,
            context=message.context or {}
        )
        
        return JSONResponse({
            "success": True,
            "response": response.get("content", ""),
            "model_used": response.get("model", "unknown"),
            "processing_time": response.get("processing_time", 0),
            "suggestions": response.get("suggestions", []),
            "context": response.get("context", {})
        })
        
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e),
            "message": "عذراً، حدث خطأ في معالجة طلبك"
        }, status_code=500)

@app.post("/api/whatsapp/send-bulk")
async def send_bulk_whatsapp_messages(bulk_message: BulkWhatsAppMessage, background_tasks: BackgroundTasks):
    """إرسال رسائل واتساب جماعية"""
    try:
        # بدء المهمة في الخلفية
        background_tasks.add_task(
            whatsapp_service.send_bulk_messages,
            bulk_message.messages,
            bulk_message.delay,
            bulk_message.mode
        )
        
        return JSONResponse({
            "success": True,
            "message": f"تم بدء إرسال {len(bulk_message.messages)} رسالة",
            "mode": bulk_message.mode,
            "estimated_time": len(bulk_message.messages) * bulk_message.delay
        })
        
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e)
        }, status_code=500)

@app.post("/api/ads/create-smart")
async def create_smart_ad(ad_request: SmartAdRequest):
    """إنشاء إعلان ذكي متطور"""
    try:
        success, ad_data, message = await smart_ads_service.create_smart_ad(
            platform=ad_request.platform,
            objective=ad_request.objective,
            strategy=ad_request.strategy,
            product_name=ad_request.product_name,
            product_description=ad_request.product_description,
            target_audience=ad_request.target_audience or {},
            budget=ad_request.budget
        )
        
        if success:
            return JSONResponse({
                "success": True,
                "ad_data": ad_data,
                "message": message,
                "strategy_used": ad_request.strategy,
                "estimated_reach": ad_data.get("estimated_reach", "غير محدد")
            })
        else:
            return JSONResponse({
                "success": False,
                "message": message
            }, status_code=400)
            
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e)
        }, status_code=500)

@app.get("/api/system/status")
async def get_system_status():
    """حالة النظام الشاملة"""
    try:
        system_info = platform_service.get_system_info()
        ai_models = await advanced_ai_service.test_models()
        
        # فحص الخدمات
        services_status = {
            "database": await database_manager.health_check(),
            "whatsapp_selenium": whatsapp_service.test_selenium_mode(),
            "whatsapp_twilio": whatsapp_service.test_twilio_mode(),
            "facebook_api": await smart_facebook_auth_service.test_connection(),
            "ai_service": len([k for k, v in ai_models.items() if v]) > 0,
            "learning_service": advanced_learning_service.is_ready(),
        }
        
        return SystemStatus(
            status="healthy" if all(services_status.values()) else "partial",
            version="6.0.0-Enhanced",
            platform=system_info["platform"],
            services=services_status,
            features=[
                "Enhanced AI with Multiple Models",
                "Advanced WhatsApp Integration",
                "Smart Ads Management",
                "Facebook Authentication",
                "Self-Learning System",
                "Cross-Platform Support",
                "External Integrations",
                "Advanced Security",
                "Real-time Analytics",
                "Notion Integration"
            ],
            ai_models=ai_models
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/learning/recommendations")
async def get_learning_recommendations():
    """الحصول على توصيات التعلم الذاتي"""
    try:
        recommendations = advanced_learning_service.get_pattern_recommendations()
        insights = advanced_learning_service.get_performance_insights()
        
        return JSONResponse({
            "success": True,
            "recommendations": recommendations,
            "insights": insights,
            "total_patterns": len(recommendations),
            "last_updated": datetime.now().isoformat()
        })
        
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e)
        }, status_code=500)

@app.post("/api/facebook/authenticate")
async def authenticate_facebook(auth_data: Dict[str, Any]):
    """توثيق Facebook متقدم"""
    try:
        auth_method = auth_data.get("method", "oauth")
        
        if auth_method == "oauth":
            success, account, message = await smart_facebook_auth_service.authenticate_with_oauth(
                code=auth_data.get("code"),
                redirect_uri=auth_data.get("redirect_uri")
            )
        elif auth_method == "business_account":
            success, account, message = await smart_facebook_auth_service.create_business_account(
                account_id=auth_data.get("account_id"),
                business_name=auth_data.get("business_name"),
                business_email=auth_data.get("business_email"),
                business_phone=auth_data.get("business_phone"),
                business_website=auth_data.get("business_website")
            )
        else:
            return JSONResponse({
                "success": False,
                "message": "طريقة التوثيق غير مدعومة"
            }, status_code=400)
        
        return JSONResponse({
            "success": success,
            "account": account,
            "message": message,
            "method_used": auth_method
        })
        
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e)
        }, status_code=500)

# ====== Health Check ======
@app.get("/api/health")
async def health_check():
    """فحص صحة التطبيق المطور"""
    uptime = datetime.now() - startup_time
    
    return {
        "status": "healthy",
        "version": "6.0.0-Enhanced",
        "uptime": str(uptime),
        "timestamp": datetime.now().isoformat(),
        "platform": platform_service.get_system_info()["platform"],
        "features": [
            "Advanced AI with Multiple Free Models (Ollama, Groq, Gemini)",
            "Enhanced WhatsApp Integration (Selenium + Twilio + Webhook)",
            "Smart Facebook Ads with 8 Unicorn Strategies",
            "Advanced Self-Learning System",
            "Cross-Platform Compatibility",
            "Free Services Integration",
            "Advanced Security & Encryption",
            "Real-time Analytics & Reports",
            "External API Integrations",
            "Notion Control Center Integration"
        ],
        "ai_models_available": [
            "Ollama (Local Free)",
            "Groq (Fast Free API)",
            "Google Gemini Flash (Free)",
            "OpenAI (Premium)"
        ],
        "unicorn_strategies": [
            "Nano Influencer",
            "User Content Factory", 
            "Viral Hooks",
            "Problem Amplification",
            "Real Scarcity",
            "Social Proof",
            "Pixel Optimization",
            "Retargeting Ladder"
        ]
    }

# ====== Startup Event ======
startup_time = datetime.now()

@app.on_event("startup")
async def startup_event():
    """عند بدء التشغيل"""
    global startup_time
    startup_time = datetime.now()
    
    print("=" * 80)
    print("🚀 Hunter Pro CRM - Enhanced Edition Starting...")
    print("=" * 80)
    
    # تهيئة قاعدة البيانات
    await database_manager.initialize()
    print("✅ Database Initialized")
    
    # تهيئة خدمات الذكاء الاصطناعي
    ai_models = await advanced_ai_service.initialize()
    print(f"✅ AI Models: {', '.join([k for k, v in ai_models.items() if v])}")
    
    # تهيئة واتساب
    whatsapp_status = whatsapp_service.initialize()
    print(f"✅ WhatsApp: {whatsapp_status}")
    
    # تهيئة Facebook
    facebook_status = await smart_facebook_auth_service.initialize()
    print(f"✅ Facebook Auth: {facebook_status}")
    
    # تهيئة نظام التعلم
    learning_status = advanced_learning_service.initialize()
    print(f"✅ Learning System: {learning_status}")
    
    # معلومات النظام
    system_info = platform_service.get_system_info()
    print(f"✅ Platform: {system_info['platform']['os']} - {system_info['platform']['device']}")
    
    print("=" * 80)
    print("🌟 Enhanced Features:")
    print("   🤖 Multiple Free AI Models (Ollama, Groq, Gemini)")
    print("   📱 Advanced WhatsApp Integration")
    print("   📊 Smart Ads with 8 Unicorn Strategies")
    print("   🔐 Advanced Facebook Authentication")
    print("   📚 Self-Learning from Interactions")
    print("   🖥️ Cross-Platform Support")
    print("   🔗 External Services Integration")
    print("   💰 Free Services Maximization")
    print("   🔒 Advanced Security & Encryption")
    print("   📈 Real-time Analytics & Reports")
    print("=" * 80)
    print("📱 Main App: http://localhost:5000")
    print("📱 Mobile App: http://localhost:5000/mobile") 
    print("🎛️ Dashboard: http://localhost:5000/dashboard")
    print("📚 API Docs: http://localhost:5000/docs")
    print("🔧 Health Check: http://localhost:5000/api/health")
    print("📊 System Status: http://localhost:5000/api/system/status")
    print("=" * 80)

# ====== Run ======
if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", 5000))
    
    print("🎯 Hunter Pro CRM Enhanced - Quick Tips:")
    print("1. إعداد AI Models: تأكد من تثبيت Ollama للنماذج المحلية المجانية")
    print("2. WhatsApp: اختر الوضع المناسب (selenium/twilio/webhook)")
    print("3. Facebook: أضف APP_ID و APP_SECRET للتوثيق")
    print("4. Free Services: Gmail SMTP، Vonage SMS، DuckDuckGo Search")
    print("5. Cross-Platform: يعمل على Windows، macOS، Linux، Docker، Raspberry Pi")
    print("")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True,
        log_level="info"
    )