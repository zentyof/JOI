from fastapi import FastAPI
from .database import engine
from .models import Base
from .routers import auth, subscription, vpn, servers, app_router

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="JOIvpn API", version="1.0.0")

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(subscription.router, prefix="/subscription", tags=["subscription"])
app.include_router(vpn.router, prefix="/vpn", tags=["vpn"])
app.include_router(servers.router, prefix="/servers", tags=["servers"])
app.include_router(app_router.router, prefix="/app", tags=["app"])

@app.get("/")
async def root():
    return {"message": "JOIvpn API"}