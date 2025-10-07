from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Импорты всех модулей
from .modules.catalog.router import router as catalog_router
from .modules.orders.router import router as orders_router
from .modules.delivery.router import router as delivery_router
from .modules.warehouse.router import router as warehouse_router
from .modules.auth.router import router as auth_router
from .modules.analytics.router import router as analytics_router

app = FastAPI(
    title="Furniture Delivery System",
    description="Система автоматизации учета реализации и доставки мебели",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ПОДКЛЮЧЕНИЕ ВСЕХ МОДУЛЕЙ
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(catalog_router, prefix="/api/catalog", tags=["Catalog"])
app.include_router(orders_router, prefix="/api/orders", tags=["Orders"])
app.include_router(delivery_router, prefix="/api/delivery", tags=["Delivery"])
app.include_router(warehouse_router, prefix="/api/warehouse", tags=["Warehouse"])
app.include_router(analytics_router, prefix="/api/analytics", tags=["Analytics"])

@app.get("/")
async def root():
    return {
        "message": "Furniture Delivery System API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": "2024-01-01T00:00:00Z"}
from fastapi.middleware.cors import CORSMiddleware

# После создания app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)