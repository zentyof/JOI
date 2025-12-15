from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Server

router = APIRouter()

@router.get("/")
async def get_servers(db: Session = Depends(get_db)):
    servers = db.query(Server).filter(Server.is_active == True).all()
    return [{"id": s.id, "location": s.location, "ping": 50, "load": s.load} for s in servers]

@router.get("/auto")
async def get_auto_server(db: Session = Depends(get_db)):
    server = db.query(Server).filter(Server.is_active == True).order_by(Server.load).first()
    return {"server_id": server.id if server else None}

@router.get("/ping")
async def get_servers_ping(db: Session = Depends(get_db)):
    servers = db.query(Server).filter(Server.is_active == True).all()
    return [{"server_id": s.id, "ping": 50} for s in servers]  # Mock ping