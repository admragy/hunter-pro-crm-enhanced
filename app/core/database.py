"""
Database Manager - مدير قاعدة البيانات
"""
import os
import sqlite3
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# قاعدة النماذج
Base = declarative_base()

class DatabaseManager:
    """مدير قاعدة البيانات"""
    
    def __init__(self):
        self.engine = None
        self.SessionLocal = None
        self.initialize_db()
    
    def initialize_db(self):
        """تهيئة قاعدة البيانات"""
        # إنشاء مجلد البيانات إذا لم يكن موجود
        os.makedirs("data", exist_ok=True)
        
        # إنشاء المحرك
        self.engine = create_engine(
            settings.DATABASE_URL,
            connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
        )
        
        # إنشاء جلسة
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine
        )
        
        # إنشاء الجداول
        Base.metadata.create_all(bind=self.engine)
    
    async def initialize(self):
        """تهيئة غير متزامنة"""
        # إنشاء الجداول الأساسية إذا لم تكن موجودة
        await self._create_basic_tables()
        return True
    
    async def _create_basic_tables(self):
        """إنشاء الجداول الأساسية"""
        with self.engine.connect() as conn:
            # جدول المستخدمين
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    email VARCHAR(100) UNIQUE,
                    hashed_password VARCHAR(255),
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            
            # جدول العملاء
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(100) NOT NULL,
                    phone VARCHAR(20),
                    email VARCHAR(100),
                    company VARCHAR(100),
                    status VARCHAR(20) DEFAULT 'active',
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            
            # جدول رسائل واتساب
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS whatsapp_messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER,
                    phone VARCHAR(20) NOT NULL,
                    message TEXT NOT NULL,
                    status VARCHAR(20) DEFAULT 'pending',
                    sent_at TIMESTAMP,
                    delivered_at TIMESTAMP,
                    read_at TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (client_id) REFERENCES clients (id)
                )
            """))
            
            # جدول الحملات الإعلانية
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS ad_campaigns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(100) NOT NULL,
                    platform VARCHAR(20) NOT NULL,
                    objective VARCHAR(50),
                    budget DECIMAL(10,2),
                    status VARCHAR(20) DEFAULT 'draft',
                    performance_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            
            # جدول المحادثات مع الذكاء الاصطناعي
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS ai_conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    message TEXT NOT NULL,
                    response TEXT NOT NULL,
                    model_used VARCHAR(50),
                    success BOOLEAN DEFAULT TRUE,
                    processing_time REAL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            """))
            
            # جدول التعلم الذاتي
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS learning_patterns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pattern_type VARCHAR(50) NOT NULL,
                    input_data TEXT,
                    output_data TEXT,
                    success_rate REAL DEFAULT 0.0,
                    usage_count INTEGER DEFAULT 1,
                    last_used TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            
            conn.commit()
    
    def get_db(self):
        """الحصول على جلسة قاعدة البيانات"""
        db = self.SessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    async def health_check(self) -> bool:
        """فحص صحة قاعدة البيانات"""
        try:
            with self.engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                return result.fetchone() is not None
        except Exception:
            return False
    
    def execute_query(self, query: str, params: dict = None):
        """تنفيذ استعلام"""
        with self.engine.connect() as conn:
            return conn.execute(text(query), params or {})
    
    def backup_database(self, backup_path: str = None):
        """نسخ احتياطي لقاعدة البيانات"""
        if not backup_path:
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"data/backups/backup_{timestamp}.db"
        
        os.makedirs(os.path.dirname(backup_path), exist_ok=True)
        
        if "sqlite" in settings.DATABASE_URL:
            import shutil
            db_path = settings.DATABASE_URL.replace("sqlite:///", "")
            shutil.copy2(db_path, backup_path)
            return backup_path
        
        return None

# إنشاء مثيل مدير قاعدة البيانات
database_manager = DatabaseManager()