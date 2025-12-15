# Примеры кода JOIvpn

## Aiogram Handler (bot/start_handler.py)

```python
from aiogram import Router, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

router = Router()

class Onboarding(StatesGroup):
    waiting_plan = State()

@router.message(commands=["start"])
async def cmd_start(message: types.Message, state: FSMContext):
    await message.answer("Добро пожаловать в JOIvpn! Выберите план: Free или Premium")
    await state.set_state(Onboarding.waiting_plan)

@router.message(Onboarding.waiting_plan)
async def process_plan(message: types.Message, state: FSMContext):
    plan = message.text.lower()
    if plan in ["free", "premium"]:
        # Вызов API для создания подписки
        await message.answer(f"План {plan} выбран. Перейдите к оплате.")
        await state.clear()
    else:
        await message.answer("Неверный план. Выберите Free или Premium.")
```

## FastAPI Endpoint (backend/auth.py)

```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import get_db
from .models import User
from .auth import create_access_token

router = APIRouter()

@router.post("/auth/telegram")
async def auth_telegram(telegram_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.telegram_id == telegram_id).first()
    if not user:
        user = User(telegram_id=telegram_id)
        db.add(user)
        db.commit()
    access_token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}
```

## iOS VPN Manager (iOS/VPNManager.swift)

```swift
import NetworkExtension

class VPNManager {
    static let shared = VPNManager()
    private var manager: NETunnelProviderManager?

    func connect(config: String) {
        // Настройка manager с Xray config
        let providerProtocol = NETunnelProviderProtocol()
        providerProtocol.providerBundleIdentifier = "com.joivpn.networkextension"
        providerProtocol.serverAddress = "joivpn"
        providerProtocol.providerConfiguration = ["config": config]

        manager = NETunnelProviderManager()
        manager?.protocolConfiguration = providerProtocol
        manager?.localizedDescription = "JOIvpn"

        manager?.saveToPreferences { error in
            if let error = error {
                print("Error saving: \(error)")
            } else {
                self.manager?.loadFromPreferences { error in
                    self.manager?.connection.startVPNTunnel()
                }
            }
        }
    }

    func disconnect() {
        manager?.connection.stopVPNTunnel()
    }
}
```

## Android VpnService (Android/VpnService.kt)

```kotlin
import android.net.VpnService
import android.os.ParcelFileDescriptor

class JOIVpnService : VpnService() {
    private var vpnInterface: ParcelFileDescriptor? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        // Настройка VPN
        val builder = Builder()
            .addAddress("10.0.0.2", 32)
            .addRoute("0.0.0.0", 0)
            .setSession("JOIvpn")

        vpnInterface = builder.establish()

        // Запуск Xray с config
        startXray(config)

        return START_STICKY
    }

    override fun onDestroy() {
        vpnInterface?.close()
        stopXray()
    }

    private fun startXray(config: String) {
        // Интеграция Xray Core
    }

    private fun stopXray() {
        // Остановка
    }
}
```

Эти примеры иллюстрируют ключевые части реализации.