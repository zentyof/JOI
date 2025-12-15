from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from ..database import get_db
from ..auth import get_current_user
from ..models import User, Subscription, Payment, Device

router = APIRouter()

@router.get("/status")
async def get_subscription_status(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    subscription = db.query(Subscription).filter(Subscription.user_id == current_user.id, Subscription.status == "active").first()
    if subscription:
        active_devices = db.query(Device).filter(Device.user_id == current_user.id, Device.is_active == True).count()
        return {
            "plan": subscription.plan,
            "end_date": subscription.end_date,
            "devices_limit": 5 if subscription.plan == "premium" else 1,
            "active_devices": active_devices
        }
    return {"plan": "free", "end_date": None, "devices_limit": 1, "active_devices": 0}

@router.post("/extend")
async def extend_subscription(plan: str, payment_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Validate payment
    payment = db.query(Payment).filter(Payment.id == payment_id, Payment.user_id == current_user.id).first()
    if not payment or payment.status != "completed":
        raise HTTPException(status_code=400, detail="Invalid payment")
    
    subscription = db.query(Subscription).filter(Subscription.user_id == current_user.id, Subscription.status == "active").first()
    if subscription:
        subscription.end_date += timedelta(days=30)  # Extend by 30 days
    else:
        new_sub = Subscription(user_id=current_user.id, plan=plan, end_date=datetime.utcnow() + timedelta(days=30))
        db.add(new_sub)
    db.commit()
    return {"success": True}

@router.get("/history")
async def get_subscription_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    subscriptions = db.query(Subscription).filter(Subscription.user_id == current_user.id).all()
    return [{"plan": s.plan, "start_date": s.start_date, "end_date": s.end_date, "amount": 10.0} for s in subscriptions]  # Mock amount