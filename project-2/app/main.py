from fastapi import FastAPI

from app.routers import products, categories, orders
from app.core.config import settings

app = FastAPI(title=settings.app_name, version=settings.app_version)



app.include_router(products.router, prefix=settings.api_prefix)
app.include_router(categories.router, prefix=settings.api_prefix)
app.include_router(orders.router, prefix=settings.api_prefix)