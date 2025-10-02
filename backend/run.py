import uvicorn
from app.database import engine
from app.models import Base

# Создание таблиц в БД
print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Database tables created successfully!")

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)