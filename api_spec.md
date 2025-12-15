# API спецификация JOIvpn Backend (FastAPI)

Backend использует FastAPI с JWT-аутентификацией. Все эндпоинты, кроме /auth/telegram, требуют Bearer token.

## Auth

### POST /auth/telegram
- **Описание**: Авторизация через Telegram. Проверяет Telegram ID и выдает JWT.
- **Параметры**: 
  - Body: { "telegram_id": int, "hash": str } (от Telegram Login Widget)
- **Ответ**: { "access_token": str, "refresh_token": str }

### POST /auth/token
- **Описание**: Обновление access token.
- **Параметры**: 
  - Body: { "refresh_token": str }
- **Ответ**: { "access_token": str }

### POST /auth/refresh
- **Описание**: То же, что /auth/token.

## Subscription

### GET /subscription/status
- **Описание**: Получить статус текущей подписки.
- **Ответ**: { "plan": str, "end_date": datetime, "devices_limit": int, "active_devices": int }

### POST /subscription/extend
- **Описание**: Продлить подписку (после оплаты).
- **Параметры**: 
  - Body: { "plan": str, "payment_id": str }
- **Ответ**: { "success": bool, "new_end_date": datetime }

### GET /subscription/history
- **Описание**: История подписок и платежей.
- **Ответ**: [{ "plan": str, "start_date": datetime, "end_date": datetime, "amount": float }]

## VPN

### GET /vpn/config
- **Описание**: Получить VPN-конфигурацию для сервера.
- **Параметры**: 
  - Query: server_id (optional, auto-select if not)
- **Ответ**: { "config": str (VLESS link), "qr_code": str (base64) }

### GET /vpn/qr
- **Описание**: Получить QR-код для конфигурации.
- **Параметры**: 
  - Query: server_id
- **Ответ**: { "qr_code": str }

### POST /vpn/rotate
- **Описание**: Сменить конфигурацию (новый ключ).
- **Ответ**: { "new_config": str }

### GET /vpn/status
- **Описание**: Статус подключения (если возможно мониторить).
- **Ответ**: { "connected": bool, "server": str, "data_used": int }

## Servers

### GET /servers
- **Описание**: Список доступных серверов.
- **Ответ**: [{ "id": int, "location": str, "ping": int, "load": float }]

### GET /servers/auto
- **Описание**: Автовыбор лучшего сервера.
- **Ответ**: { "server_id": int }

### GET /servers/ping
- **Описание**: Ping всех серверов.
- **Ответ**: [{ "server_id": int, "ping": int }]

## App

### GET /app/version
- **Описание**: Версия приложения.
- **Ответ**: { "ios": str, "android": str }

### GET /app/notifications
- **Описание**: Уведомления для пользователя.
- **Ответ**: [{ "title": str, "message": str, "date": datetime }]

### POST /app/support
- **Описание**: Отправить сообщение в поддержку.
- **Параметры**: 
  - Body: { "message": str }
- **Ответ**: { "success": bool }

Все эндпоинты используют JSON. Ошибки возвращают { "error": str } с кодом 400/401/500.