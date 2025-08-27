from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
from models import Base

# Configuração do banco de dados
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

# SQLite para desenvolvimento, PostgreSQL para produção
if DATABASE_URL.startswith("postgresql"):
    engine = create_engine(DATABASE_URL)
else:
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Criar tabelas
def create_tables():
    Base.metadata.create_all(bind=engine)

# Obter sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
