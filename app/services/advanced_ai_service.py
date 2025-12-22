"""
Advanced AI Service - خدمة الذكاء الاصطناعي المتقدمة
دعم نماذج متعددة مجانية مع التوجيه الذكي
"""

import os
import asyncio
import json
import time
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime, timedelta
import aiohttp
import httpx
from pydantic import BaseModel
import logging

logger = logging.getLogger(__name__)

class AIModel(BaseModel):
    """نموذج الذكاء الاصطناعي"""
    name: str
    provider: str
    endpoint: str
    free: bool = True
    speed: str = "medium"  # fast, medium, slow
    quality: str = "good"  # excellent, good, fair
    max_tokens: int = 2000
    available: bool = False

class AIResponse(BaseModel):
    """استجابة الذكاء الاصطناعي"""
    content: str
    model: str
    provider: str
    processing_time: float
    tokens_used: int
    suggestions: List[str] = []
    context: Dict[str, Any] = {}

class AdvancedAIService:
    """خدمة الذكاء الاصطناعي المتقدمة"""
    
    def __init__(self):
        self.models = {
            "ollama_llama3": AIModel(
                name="Llama 3 8B",
                provider="ollama",
                endpoint="http://localhost:11434/api/generate",
                free=True,
                speed="medium",
                quality="excellent",
                max_tokens=2000
            ),
            "ollama_mistral": AIModel(
                name="Mistral 7B",
                provider="ollama", 
                endpoint="http://localhost:11434/api/generate",
                free=True,
                speed="fast",
                quality="good",
                max_tokens=1500
            ),
            "groq_llama": AIModel(
                name="Llama 3 70B",
                provider="groq",
                endpoint="https://api.groq.com/openai/v1/chat/completions",
                free=True,
                speed="fast",
                quality="excellent", 
                max_tokens=2000
            ),
            "groq_mixtral": AIModel(
                name="Mixtral 8x7B",
                provider="groq",
                endpoint="https://api.groq.com/openai/v1/chat/completions",
                free=True,
                speed="fast",
                quality="excellent",
                max_tokens=2000
            ),
            "gemini_flash": AIModel(
                name="Gemini 1.5 Flash",
                provider="google",
                endpoint="https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent",
                free=True,
                speed="fast",
                quality="excellent",
                max_tokens=2000
            ),
            "openai_gpt35": AIModel(
                name="GPT-3.5 Turbo",
                provider="openai",
                endpoint="https://api.openai.com/v1/chat/completions",
                free=False,
                speed="fast",
                quality="excellent",
                max_tokens=2000
            ),
            "openai_gpt4": AIModel(
                name="GPT-4",
                provider="openai", 
                endpoint="https://api.openai.com/v1/chat/completions",
                free=False,
                speed="medium",
                quality="excellent",
                max_tokens=2000
            )
        }
        
        self.fallback_order = [
            "ollama_llama3",
            "groq_llama", 
            "gemini_flash",
            "groq_mixtral",
            "ollama_mistral",
            "openai_gpt35",
            "openai_gpt4"
        ]
        
        self.response_cache = {}
        self.usage_stats = {}
    
    async def initialize(self) -> Dict[str, bool]:
        """تهيئة وفحص جميع النماذج"""
        results = {}
        
        for model_id, model in self.models.items():
            try:
                is_available = await self._test_model(model_id)
                self.models[model_id].available = is_available
                results[model_id] = is_available
                
                if is_available:
                    logger.info(f"✅ AI Model {model.name} ({model.provider}) - Available")
                else:
                    logger.warning(f"❌ AI Model {model.name} ({model.provider}) - Not Available")
                    
            except Exception as e:
                logger.error(f"❌ Error testing {model.name}: {str(e)}")
                results[model_id] = False
        
        available_count = sum(results.values())
        logger.info(f"🤖 AI Service: {available_count}/{len(results)} models available")
        
        return results
    
    async def _test_model(self, model_id: str) -> bool:
        """فحص نموذج معين"""
        model = self.models.get(model_id)
        if not model:
            return False
        
        try:
            if model.provider == "ollama":
                return await self._test_ollama()
            elif model.provider == "groq":
                return await self._test_groq()
            elif model.provider == "google":
                return await self._test_gemini()
            elif model.provider == "openai":
                return await self._test_openai()
            
        except Exception as e:
            logger.debug(f"Model test failed for {model_id}: {str(e)}")
            return False
        
        return False
    
    async def _test_ollama(self) -> bool:
        """فحص Ollama"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get("http://localhost:11434/api/tags", timeout=5) as response:
                    if response.status == 200:
                        data = await response.json()
                        return len(data.get("models", [])) > 0
        except:
            pass
        return False
    
    async def _test_groq(self) -> bool:
        """فحص Groq"""
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            return False
        
        try:
            async with aiohttp.ClientSession() as session:
                headers = {"Authorization": f"Bearer {api_key}"}
                async with session.get("https://api.groq.com/openai/v1/models", 
                                     headers=headers, timeout=10) as response:
                    return response.status == 200
        except:
            pass
        return False
    
    async def _test_gemini(self) -> bool:
        """فحص Google Gemini"""
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return False
        
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=10) as response:
                    return response.status == 200
        except:
            pass
        return False
    
    async def _test_openai(self) -> bool:
        """فحص OpenAI"""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return False
        
        try:
            headers = {"Authorization": f"Bearer {api_key}"}
            async with aiohttp.ClientSession() as session:
                async with session.get("https://api.openai.com/v1/models",
                                     headers=headers, timeout=10) as response:
                    return response.status == 200
        except:
            pass
        return False
    
    async def generate(self, 
                      prompt: str,
                      system_prompt: Optional[str] = None,
                      temperature: float = 0.7,
                      max_tokens: int = 1000,
                      context: Dict[str, Any] = None,
                      user_id: Optional[str] = None,
                      model_preference: Optional[str] = None) -> Dict[str, Any]:
        """توليد استجابة ذكية"""
        
        start_time = time.time()
        context = context or {}
        
        # البحث في الكاش
        cache_key = self._get_cache_key(prompt, system_prompt, temperature)
        if cache_key in self.response_cache:
            cached = self.response_cache[cache_key]
            cached["from_cache"] = True
            return cached
        
        # اختيار النموذج الأمثل
        model_id = await self._select_best_model(prompt, model_preference)
        
        if not model_id:
            return {
                "content": "عذراً، لا توجد نماذج ذكاء اصطناعي متاحة حالياً.",
                "model": "fallback",
                "provider": "system",
                "processing_time": 0.0,
                "tokens_used": 0,
                "error": "No AI models available"
            }
        
        try:
            response = await self._generate_with_model(
                model_id, prompt, system_prompt, temperature, max_tokens
            )
            
            processing_time = time.time() - start_time
            response["processing_time"] = processing_time
            
            # إضافة الاقتراحات
            response["suggestions"] = await self._generate_suggestions(prompt, response["content"])
            
            # حفظ في الكاش
            self.response_cache[cache_key] = response
            
            # تحديث الإحصائيات
            self._update_usage_stats(model_id, processing_time, response.get("tokens_used", 0))
            
            return response
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return {
                "content": f"عذراً، حدث خطأ: {str(e)}",
                "model": model_id,
                "provider": self.models[model_id].provider,
                "processing_time": time.time() - start_time,
                "tokens_used": 0,
                "error": str(e)
            }
    
    async def _select_best_model(self, prompt: str, preference: Optional[str] = None) -> Optional[str]:
        """اختيار أفضل نموذج بناءً على المحتوى والأولوية"""
        
        # إذا كان هناك تفضيل محدد
        if preference and preference in self.models and self.models[preference].available:
            return preference
        
        # الأولوية للنماذج المجانية والسريعة
        available_models = [mid for mid, model in self.models.items() if model.available]
        
        if not available_models:
            return None
        
        # للمهام السريعة والبسيطة
        if len(prompt) < 100:
            fast_models = [mid for mid in available_models 
                          if self.models[mid].speed == "fast" and self.models[mid].free]
            if fast_models:
                return fast_models[0]
        
        # للمهام المعقدة
        if len(prompt) > 500:
            quality_models = [mid for mid in available_models 
                            if self.models[mid].quality == "excellent"]
            if quality_models:
                return quality_models[0]
        
        # الترتيب الافتراضي
        for model_id in self.fallback_order:
            if model_id in available_models:
                return model_id
        
        return available_models[0] if available_models else None
    
    async def _generate_with_model(self, model_id: str, prompt: str, 
                                 system_prompt: Optional[str], temperature: float, 
                                 max_tokens: int) -> Dict[str, Any]:
        """توليد باستخدام نموذج محدد"""
        
        model = self.models[model_id]
        
        if model.provider == "ollama":
            return await self._generate_ollama(model, prompt, system_prompt, temperature, max_tokens)
        elif model.provider == "groq":
            return await self._generate_groq(model, prompt, system_prompt, temperature, max_tokens)
        elif model.provider == "google":
            return await self._generate_gemini(model, prompt, system_prompt, temperature, max_tokens)
        elif model.provider == "openai":
            return await self._generate_openai(model, prompt, system_prompt, temperature, max_tokens)
        
        raise Exception(f"Unknown provider: {model.provider}")
    
    async def _generate_ollama(self, model: AIModel, prompt: str, system_prompt: Optional[str], 
                             temperature: float, max_tokens: int) -> Dict[str, Any]:
        """توليد باستخدام Ollama"""
        
        full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
        
        payload = {
            "model": "llama3:8b",  # النموذج الافتراضي
            "prompt": full_prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(model.endpoint, json=payload, timeout=30) as response:
                if response.status == 200:
                    data = await response.json()
                    return {
                        "content": data.get("response", ""),
                        "model": model.name,
                        "provider": model.provider,
                        "tokens_used": len(data.get("response", "").split())
                    }
                else:
                    raise Exception(f"Ollama API error: {response.status}")
    
    async def _generate_groq(self, model: AIModel, prompt: str, system_prompt: Optional[str],
                           temperature: float, max_tokens: int) -> Dict[str, Any]:
        """توليد باستخدام Groq"""
        
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise Exception("GROQ_API_KEY not found")
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        payload = {
            "model": "llama3-70b-8192",
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": False
        }
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(model.endpoint, json=payload, headers=headers, timeout=30) as response:
                if response.status == 200:
                    data = await response.json()
                    choice = data["choices"][0]
                    return {
                        "content": choice["message"]["content"],
                        "model": model.name,
                        "provider": model.provider,
                        "tokens_used": data["usage"]["total_tokens"]
                    }
                else:
                    error_text = await response.text()
                    raise Exception(f"Groq API error: {response.status} - {error_text}")
    
    async def _generate_gemini(self, model: AIModel, prompt: str, system_prompt: Optional[str],
                             temperature: float, max_tokens: int) -> Dict[str, Any]:
        """توليد باستخدام Google Gemini"""
        
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise Exception("GOOGLE_API_KEY not found")
        
        full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
        
        payload = {
            "contents": [{
                "parts": [{"text": full_prompt}]
            }],
            "generationConfig": {
                "temperature": temperature,
                "maxOutputTokens": max_tokens
            }
        }
        
        url = f"{model.endpoint}?key={api_key}"
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload, timeout=30) as response:
                if response.status == 200:
                    data = await response.json()
                    candidates = data.get("candidates", [])
                    if candidates:
                        content = candidates[0]["content"]["parts"][0]["text"]
                        return {
                            "content": content,
                            "model": model.name,
                            "provider": model.provider,
                            "tokens_used": len(content.split())
                        }
                    else:
                        raise Exception("No candidates in Gemini response")
                else:
                    error_text = await response.text()
                    raise Exception(f"Gemini API error: {response.status} - {error_text}")
    
    async def _generate_openai(self, model: AIModel, prompt: str, system_prompt: Optional[str],
                             temperature: float, max_tokens: int) -> Dict[str, Any]:
        """توليد باستخدام OpenAI"""
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise Exception("OPENAI_API_KEY not found")
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        payload = {
            "model": "gpt-3.5-turbo",
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(model.endpoint, json=payload, headers=headers, timeout=30) as response:
                if response.status == 200:
                    data = await response.json()
                    choice = data["choices"][0]
                    return {
                        "content": choice["message"]["content"],
                        "model": model.name,
                        "provider": model.provider,
                        "tokens_used": data["usage"]["total_tokens"]
                    }
                else:
                    error_text = await response.text()
                    raise Exception(f"OpenAI API error: {response.status} - {error_text}")
    
    async def _generate_suggestions(self, prompt: str, response: str) -> List[str]:
        """توليد اقتراحات ذكية"""
        suggestions = []
        
        # اقتراحات بناءً على نوع المحتوى
        if "تسويق" in prompt or "إعلان" in prompt:
            suggestions.extend([
                "إنشاء حملة إعلانية",
                "تحليل الجمهور المستهدف", 
                "كتابة محتوى إبداعي"
            ])
        
        if "عميل" in prompt or "مبيعات" in prompt:
            suggestions.extend([
                "متابعة العميل",
                "إرسال عرض سعر",
                "تحديث حالة العميل"
            ])
        
        if "واتساب" in prompt:
            suggestions.extend([
                "إرسال رسالة جماعية",
                "إنشاء قالب رسالة",
                "تحليل تفاعل الرسائل"
            ])
        
        return suggestions[:3]  # أقصى 3 اقتراحات
    
    def _get_cache_key(self, prompt: str, system_prompt: Optional[str], temperature: float) -> str:
        """توليد مفتاح الكاش"""
        import hashlib
        content = f"{prompt}_{system_prompt}_{temperature}"
        return hashlib.md5(content.encode()).hexdigest()
    
    def _update_usage_stats(self, model_id: str, processing_time: float, tokens_used: int):
        """تحديث إحصائيات الاستخدام"""
        if model_id not in self.usage_stats:
            self.usage_stats[model_id] = {
                "requests": 0,
                "total_time": 0.0,
                "total_tokens": 0,
                "average_time": 0.0,
                "last_used": None
            }
        
        stats = self.usage_stats[model_id]
        stats["requests"] += 1
        stats["total_time"] += processing_time
        stats["total_tokens"] += tokens_used
        stats["average_time"] = stats["total_time"] / stats["requests"]
        stats["last_used"] = datetime.now().isoformat()
    
    async def test_models(self) -> Dict[str, bool]:
        """فحص جميع النماذج"""
        return await self.initialize()
    
    async def generate_bulk(self, prompts: List[str], **kwargs) -> List[Dict[str, Any]]:
        """توليد عدة استجابات"""
        tasks = []
        for prompt in prompts:
            task = self.generate(prompt, **kwargs)
            tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        processed_results = []
        for result in results:
            if isinstance(result, Exception):
                processed_results.append({
                    "content": f"خطأ: {str(result)}",
                    "model": "error",
                    "provider": "system",
                    "processing_time": 0.0,
                    "tokens_used": 0,
                    "error": str(result)
                })
            else:
                processed_results.append(result)
        
        return processed_results
    
    def get_usage_stats(self) -> Dict[str, Any]:
        """الحصول على إحصائيات الاستخدام"""
        return {
            "models_stats": self.usage_stats,
            "cache_size": len(self.response_cache),
            "available_models": [mid for mid, model in self.models.items() if model.available],
            "total_requests": sum(stats.get("requests", 0) for stats in self.usage_stats.values())
        }
    
    def clear_cache(self):
        """مسح الكاش"""
        self.response_cache.clear()
        logger.info("AI response cache cleared")

# إنشاء مثيل الخدمة
advanced_ai_service = AdvancedAIService()