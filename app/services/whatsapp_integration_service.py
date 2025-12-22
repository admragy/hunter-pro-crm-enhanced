"""
WhatsApp Integration Service - خدمة تكامل واتساب المتقدمة
دعم وضعيات متعددة: Selenium, Twilio, Webhook, Local
"""

import os
import asyncio
import json
import time
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime, timedelta
from enum import Enum
import logging

# Selenium imports (optional)
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.options import Options
    SELENIUM_AVAILABLE = True
except ImportError:
    SELENIUM_AVAILABLE = False

# Twilio imports (optional)
try:
    from twilio.rest import Client as TwilioClient
    TWILIO_AVAILABLE = True
except ImportError:
    TWILIO_AVAILABLE = False

import aiohttp
import httpx
from pydantic import BaseModel

logger = logging.getLogger(__name__)

class WhatsAppMode(str, Enum):
    """أوضاع واتساب"""
    SELENIUM = "selenium"
    TWILIO = "twilio" 
    WEBHOOK = "webhook"
    LOCAL = "local"

class MessageStatus(str, Enum):
    """حالة الرسالة"""
    PENDING = "pending"
    SENT = "sent"
    DELIVERED = "delivered"
    READ = "read"
    FAILED = "failed"

class WhatsAppMessage(BaseModel):
    """نموذج رسالة واتساب"""
    id: Optional[str] = None
    phone: str
    message: str
    media_url: Optional[str] = None
    media_type: Optional[str] = None  # image, document, audio, video
    template_name: Optional[str] = None
    status: MessageStatus = MessageStatus.PENDING
    sent_at: Optional[datetime] = None
    delivered_at: Optional[datetime] = None
    read_at: Optional[datetime] = None
    error: Optional[str] = None

class WhatsAppContact(BaseModel):
    """نموذج جهة اتصال واتساب"""
    phone: str
    name: Optional[str] = None
    profile_pic: Optional[str] = None
    last_seen: Optional[datetime] = None
    is_business: bool = False
    status: str = "unknown"

class WhatsAppIntegrationService:
    """خدمة تكامل واتساب المتقدمة"""
    
    def __init__(self):
        self.mode = WhatsAppMode(os.getenv("WHATSAPP_MODE", "selenium"))
        self.driver = None
        self.twilio_client = None
        self.webhook_url = os.getenv("WHATSAPP_WEBHOOK_URL")
        self.access_token = os.getenv("WHATSAPP_ACCESS_TOKEN")
        self.phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
        
        self.message_queue = []
        self.sent_messages = {}
        self.contacts = {}
        self.templates = {}
        
        self.is_initialized = False
        self.session_active = False
        
    def initialize(self) -> str:
        """تهيئة خدمة واتساب"""
        try:
            if self.mode == WhatsAppMode.SELENIUM:
                return self._initialize_selenium()
            elif self.mode == WhatsAppMode.TWILIO:
                return self._initialize_twilio()
            elif self.mode == WhatsAppMode.WEBHOOK:
                return self._initialize_webhook()
            elif self.mode == WhatsAppMode.LOCAL:
                return self._initialize_local()
        except Exception as e:
            logger.error(f"WhatsApp initialization failed: {str(e)}")
            return f"Failed: {str(e)}"
    
    def _initialize_selenium(self) -> str:
        """تهيئة وضع Selenium"""
        if not SELENIUM_AVAILABLE:
            return "Selenium not installed"
        
        try:
            options = Options()
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            
            # إضافة user data للحفاظ على الجلسة
            user_data_dir = os.getenv("WHATSAPP_USER_DATA_DIR", "./whatsapp_session")
            options.add_argument(f"--user-data-dir={user_data_dir}")
            
            # وضع headless اختياري
            if os.getenv("WHATSAPP_HEADLESS", "false").lower() == "true":
                options.add_argument("--headless")
            
            self.driver = webdriver.Chrome(options=options)
            self.is_initialized = True
            
            logger.info("✅ WhatsApp Selenium mode initialized")
            return "Selenium Ready"
            
        except Exception as e:
            logger.error(f"Selenium initialization failed: {str(e)}")
            return f"Selenium Failed: {str(e)}"
    
    def _initialize_twilio(self) -> str:
        """تهيئة وضع Twilio"""
        if not TWILIO_AVAILABLE:
            return "Twilio not installed"
        
        account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        
        if not account_sid or not auth_token:
            return "Twilio credentials missing"
        
        try:
            self.twilio_client = TwilioClient(account_sid, auth_token)
            # اختبار الاتصال
            self.twilio_client.api.accounts(account_sid).fetch()
            
            self.is_initialized = True
            logger.info("✅ WhatsApp Twilio mode initialized")
            return "Twilio Ready"
            
        except Exception as e:
            logger.error(f"Twilio initialization failed: {str(e)}")
            return f"Twilio Failed: {str(e)}"
    
    def _initialize_webhook(self) -> str:
        """تهيئة وضع Webhook"""
        if not self.webhook_url or not self.access_token:
            return "Webhook credentials missing"
        
        self.is_initialized = True
        logger.info("✅ WhatsApp Webhook mode initialized")
        return "Webhook Ready"
    
    def _initialize_local(self) -> str:
        """تهيئة وضع محلي (للتطوير)"""
        self.is_initialized = True
        logger.info("✅ WhatsApp Local mode initialized (Development Only)")
        return "Local Mode Ready"
    
    async def send_message(self, phone: str, message: str, 
                          media_url: Optional[str] = None,
                          template_name: Optional[str] = None) -> Tuple[bool, str, Dict[str, Any]]:
        """إرسال رسالة واتساب"""
        
        if not self.is_initialized:
            return False, "WhatsApp service not initialized", {}
        
        # تنظيف رقم الهاتف
        clean_phone = self._clean_phone_number(phone)
        
        # إنشاء كائن الرسالة
        whatsapp_msg = WhatsAppMessage(
            phone=clean_phone,
            message=message,
            media_url=media_url,
            template_name=template_name,
            sent_at=datetime.now()
        )
        
        try:
            if self.mode == WhatsAppMode.SELENIUM:
                return await self._send_selenium(whatsapp_msg)
            elif self.mode == WhatsAppMode.TWILIO:
                return await self._send_twilio(whatsapp_msg)
            elif self.mode == WhatsAppMode.WEBHOOK:
                return await self._send_webhook(whatsapp_msg)
            elif self.mode == WhatsAppMode.LOCAL:
                return await self._send_local(whatsapp_msg)
                
        except Exception as e:
            logger.error(f"Send message failed: {str(e)}")
            return False, str(e), {}
    
    async def _send_selenium(self, msg: WhatsAppMessage) -> Tuple[bool, str, Dict[str, Any]]:
        """إرسال عبر Selenium"""
        try:
            if not self.session_active:
                # فتح واتساب ويب
                self.driver.get("https://web.whatsapp.com")
                
                # انتظار تسجيل الدخول
                wait = WebDriverWait(self.driver, 60)
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='chat-list']")))
                self.session_active = True
                
                logger.info("✅ WhatsApp Web session active")
            
            # البحث عن الرقم أو فتح محادثة جديدة
            search_url = f"https://web.whatsapp.com/send?phone={msg.phone}&text="
            self.driver.get(search_url)
            
            # انتظار تحميل المحادثة
            wait = WebDriverWait(self.driver, 20)
            
            # كتابة الرسالة
            if msg.message:
                # البحث عن مربع النص
                text_box = wait.until(EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "[data-testid='conversation-compose-box-input']")
                ))
                
                text_box.clear()
                text_box.send_keys(msg.message)
                
                # إرسال الرسالة
                send_button = self.driver.find_element(By.CSS_SELECTOR, "[data-testid='compose-btn-send']")
                send_button.click()
                
                # انتظار الإرسال
                await asyncio.sleep(2)
            
            # إرسال وسائط إضافية
            if msg.media_url:
                await self._send_media_selenium(msg.media_url, msg.media_type or "image")
            
            msg.status = MessageStatus.SENT
            msg.sent_at = datetime.now()
            
            # حفظ الرسالة
            self.sent_messages[f"{msg.phone}_{int(time.time())}"] = msg
            
            return True, "Message sent successfully", {
                "phone": msg.phone,
                "message": msg.message,
                "sent_at": msg.sent_at.isoformat(),
                "method": "selenium"
            }
            
        except Exception as e:
            logger.error(f"Selenium send failed: {str(e)}")
            return False, str(e), {}
    
    async def _send_twilio(self, msg: WhatsAppMessage) -> Tuple[bool, str, Dict[str, Any]]:
        """إرسال عبر Twilio"""
        try:
            from_number = f"whatsapp:{os.getenv('TWILIO_WHATSAPP_NUMBER', '+14155238886')}"
            to_number = f"whatsapp:{msg.phone}"
            
            # إرسال رسالة نصية
            if msg.message:
                message = self.twilio_client.messages.create(
                    body=msg.message,
                    from_=from_number,
                    to=to_number
                )
                
                msg.id = message.sid
                msg.status = MessageStatus.SENT
                
            # إرسال وسائط
            if msg.media_url:
                media_message = self.twilio_client.messages.create(
                    media_url=[msg.media_url],
                    from_=from_number,
                    to=to_number
                )
                
                msg.media_id = media_message.sid
            
            self.sent_messages[msg.id] = msg
            
            return True, "Message sent via Twilio", {
                "message_sid": msg.id,
                "phone": msg.phone,
                "sent_at": msg.sent_at.isoformat(),
                "method": "twilio"
            }
            
        except Exception as e:
            logger.error(f"Twilio send failed: {str(e)}")
            return False, str(e), {}
    
    async def _send_webhook(self, msg: WhatsAppMessage) -> Tuple[bool, str, Dict[str, Any]]:
        """إرسال عبر Webhook (WhatsApp Business API)"""
        try:
            url = f"https://graph.facebook.com/v18.0/{self.phone_number_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            # رسالة نصية
            if msg.template_name:
                # رسالة قالب
                payload = {
                    "messaging_product": "whatsapp",
                    "to": msg.phone,
                    "type": "template",
                    "template": {
                        "name": msg.template_name,
                        "language": {"code": "ar"}
                    }
                }
            else:
                # رسالة نص حر
                payload = {
                    "messaging_product": "whatsapp",
                    "to": msg.phone,
                    "type": "text",
                    "text": {"body": msg.message}
                }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload, headers=headers) as response:
                    if response.status == 200:
                        data = await response.json()
                        msg.id = data["messages"][0]["id"]
                        msg.status = MessageStatus.SENT
                        
                        # إرسال وسائط منفصلة
                        if msg.media_url:
                            await self._send_media_webhook(msg.phone, msg.media_url, msg.media_type)
                        
                        self.sent_messages[msg.id] = msg
                        
                        return True, "Message sent via Webhook", {
                            "message_id": msg.id,
                            "phone": msg.phone,
                            "sent_at": msg.sent_at.isoformat(),
                            "method": "webhook"
                        }
                    else:
                        error_text = await response.text()
                        return False, f"Webhook error: {error_text}", {}
                        
        except Exception as e:
            logger.error(f"Webhook send failed: {str(e)}")
            return False, str(e), {}
    
    async def _send_local(self, msg: WhatsAppMessage) -> Tuple[bool, str, Dict[str, Any]]:
        """إرسال محلي (للتطوير فقط)"""
        # محاكاة الإرسال
        await asyncio.sleep(1)
        
        msg.id = f"local_{int(time.time())}"
        msg.status = MessageStatus.SENT
        
        self.sent_messages[msg.id] = msg
        
        logger.info(f"📱 LOCAL MESSAGE: To {msg.phone}: {msg.message}")
        
        return True, "Message sent (Local Mode)", {
            "message_id": msg.id,
            "phone": msg.phone,
            "message": msg.message,
            "sent_at": msg.sent_at.isoformat(),
            "method": "local"
        }
    
    async def send_bulk_messages(self, messages: List[Dict[str, str]], 
                               delay: int = 1, mode: Optional[str] = None) -> Dict[str, Any]:
        """إرسال رسائل جماعية"""
        
        if mode:
            original_mode = self.mode
            self.mode = WhatsAppMode(mode)
        
        results = {
            "total": len(messages),
            "sent": 0,
            "failed": 0,
            "results": []
        }
        
        for i, msg_data in enumerate(messages):
            try:
                phone = msg_data.get("phone")
                message = msg_data.get("message")
                media_url = msg_data.get("media_url")
                
                if not phone or not message:
                    results["failed"] += 1
                    results["results"].append({
                        "index": i,
                        "phone": phone,
                        "success": False,
                        "error": "Missing phone or message"
                    })
                    continue
                
                success, error_msg, data = await self.send_message(
                    phone=phone,
                    message=message,
                    media_url=media_url
                )
                
                if success:
                    results["sent"] += 1
                    results["results"].append({
                        "index": i,
                        "phone": phone,
                        "success": True,
                        "data": data
                    })
                else:
                    results["failed"] += 1
                    results["results"].append({
                        "index": i,
                        "phone": phone,
                        "success": False,
                        "error": error_msg
                    })
                
                # تأخير بين الرسائل
                if i < len(messages) - 1:
                    await asyncio.sleep(delay)
                    
            except Exception as e:
                results["failed"] += 1
                results["results"].append({
                    "index": i,
                    "phone": msg_data.get("phone", "unknown"),
                    "success": False,
                    "error": str(e)
                })
        
        # إرجاع الوضع الأصلي
        if mode:
            self.mode = original_mode
        
        logger.info(f"📊 Bulk send complete: {results['sent']}/{results['total']} sent")
        
        return results
    
    async def _send_media_selenium(self, media_url: str, media_type: str):
        """إرسال وسائط عبر Selenium"""
        try:
            # تحميل الملف محلياً أولاً
            local_file = await self._download_media(media_url)
            
            # النقر على زر المرفقات
            attach_button = self.driver.find_element(By.CSS_SELECTOR, "[data-testid='clip']")
            attach_button.click()
            
            await asyncio.sleep(1)
            
            # اختيار نوع الوسائط
            if media_type in ["image", "photo"]:
                media_button = self.driver.find_element(By.CSS_SELECTOR, "[data-testid='media-selector']")
            elif media_type in ["document", "file"]:
                media_button = self.driver.find_element(By.CSS_SELECTOR, "[data-testid='document-selector']")
            else:
                media_button = self.driver.find_element(By.CSS_SELECTOR, "[data-testid='media-selector']")
            
            media_button.click()
            
            # رفع الملف
            file_input = self.driver.find_element(By.CSS_SELECTOR, "input[type='file']")
            file_input.send_keys(local_file)
            
            await asyncio.sleep(2)
            
            # إرسال
            send_button = self.driver.find_element(By.CSS_SELECTOR, "[data-testid='send-button']")
            send_button.click()
            
            # حذف الملف المؤقت
            os.remove(local_file)
            
        except Exception as e:
            logger.error(f"Media send failed: {str(e)}")
    
    async def _send_media_webhook(self, phone: str, media_url: str, media_type: str):
        """إرسال وسائط عبر Webhook"""
        try:
            url = f"https://graph.facebook.com/v18.0/{self.phone_number_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            # تحديد نوع الوسائط
            if media_type in ["image", "photo"]:
                message_type = "image"
            elif media_type in ["document", "file", "pdf"]:
                message_type = "document"
            elif media_type in ["audio", "voice"]:
                message_type = "audio"
            elif media_type in ["video"]:
                message_type = "video"
            else:
                message_type = "document"
            
            payload = {
                "messaging_product": "whatsapp",
                "to": phone,
                "type": message_type,
                message_type: {
                    "link": media_url
                }
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload, headers=headers) as response:
                    if response.status != 200:
                        error_text = await response.text()
                        logger.error(f"Media webhook error: {error_text}")
                        
        except Exception as e:
            logger.error(f"Media webhook send failed: {str(e)}")
    
    async def _download_media(self, url: str) -> str:
        """تحميل وسائط مؤقتاً"""
        try:
            import tempfile
            import aiofiles
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        # تحديد نوع الملف
                        content_type = response.headers.get('content-type', '')
                        if 'image' in content_type:
                            suffix = '.jpg'
                        elif 'pdf' in content_type:
                            suffix = '.pdf'
                        elif 'video' in content_type:
                            suffix = '.mp4'
                        else:
                            suffix = '.file'
                        
                        # إنشاء ملف مؤقت
                        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
                            content = await response.read()
                            tmp_file.write(content)
                            return tmp_file.name
                            
        except Exception as e:
            logger.error(f"Media download failed: {str(e)}")
            raise
    
    def _clean_phone_number(self, phone: str) -> str:
        """تنظيف رقم الهاتف"""
        # إزالة المسافات والرموز
        cleaned = ''.join(char for char in phone if char.isdigit() or char == '+')
        
        # إضافة رمز الدولة المصرية إذا لم يكن موجود
        if not cleaned.startswith('+'):
            if cleaned.startswith('01'):
                cleaned = '+2' + cleaned
            elif not cleaned.startswith('2'):
                cleaned = '+2' + cleaned
            else:
                cleaned = '+' + cleaned
        
        return cleaned
    
    def test_selenium_mode(self) -> bool:
        """فحص وضع Selenium"""
        return SELENIUM_AVAILABLE and self.mode == WhatsAppMode.SELENIUM
    
    def test_twilio_mode(self) -> bool:
        """فحص وضع Twilio"""
        return TWILIO_AVAILABLE and self.mode == WhatsAppMode.TWILIO and self.twilio_client is not None
    
    async def get_message_status(self, message_id: str) -> Optional[MessageStatus]:
        """الحصول على حالة الرسالة"""
        if message_id in self.sent_messages:
            return self.sent_messages[message_id].status
        return None
    
    async def get_contacts(self) -> List[WhatsAppContact]:
        """الحصول على جهات الاتصال"""
        return list(self.contacts.values())
    
    async def create_template(self, name: str, content: str, language: str = "ar") -> bool:
        """إنشاء قالب رسالة"""
        self.templates[name] = {
            "name": name,
            "content": content,
            "language": language,
            "created_at": datetime.now().isoformat()
        }
        return True
    
    def get_usage_stats(self) -> Dict[str, Any]:
        """إحصائيات الاستخدام"""
        total_sent = len(self.sent_messages)
        successful = len([msg for msg in self.sent_messages.values() 
                         if msg.status == MessageStatus.SENT])
        
        return {
            "mode": self.mode.value,
            "is_initialized": self.is_initialized,
            "session_active": self.session_active,
            "total_messages": total_sent,
            "successful_messages": successful,
            "success_rate": (successful / total_sent * 100) if total_sent > 0 else 0,
            "contacts_count": len(self.contacts),
            "templates_count": len(self.templates)
        }
    
    def cleanup(self):
        """تنظيف الموارد"""
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
            self.driver = None
        
        self.session_active = False
        logger.info("🧹 WhatsApp service cleaned up")

# إنشاء مثيل الخدمة
whatsapp_service = WhatsAppIntegrationService()