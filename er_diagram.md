# ER-диаграмма базы данных JOIvpn

База данных PostgreSQL используется для хранения всех данных сервиса.

## Основные таблицы:

- **users**: Пользователи
  - id (PK)
  - telegram_id (unique)
  - email
  - created_at
  - updated_at

- **subscriptions**: Подписки
  - id (PK)
  - user_id (FK to users)
  - plan (enum: free, premium, etc.)
  - start_date
  - end_date
  - status (active, expired, cancelled)
  - auto_renew

- **devices**: Устройства
  - id (PK)
  - user_id (FK to users)
  - device_id (unique per user)
  - fingerprint
  - last_seen
  - is_active

- **servers**: VPN-сервера
  - id (PK)
  - location (country/city)
  - ip_address
  - config_json (encrypted)
  - is_active
  - load (current connections)

- **payments**: Платежи
  - id (PK)
  - user_id (FK to users)
  - amount
  - currency
  - method (crypto, telegram_payments)
  - status (pending, completed, failed)
  - created_at

- **referrals**: Реферальная система
  - id (PK)
  - referrer_id (FK to users)
  - referred_id (FK to users)
  - reward_amount
  - created_at

- **logs**: Логи подключений (для мониторинга)
  - id (PK)
  - user_id (FK to users)
  - server_id (FK to servers)
  - connected_at
  - disconnected_at
  - data_used

## ER-диаграмма

```mermaid
erDiagram
    users ||--o{ subscriptions : has
    users ||--o{ devices : owns
    users ||--o{ payments : makes
    users ||--o{ referrals : refers
    users ||--o{ logs : generates
    servers ||--o{ logs : hosts
    referrals }o--|| users : referred_by
```

### Объяснение связей:
- Один пользователь может иметь несколько подписок, устройств, платежей, рефералов и логов.
- Один сервер может иметь несколько логов подключений.
- Рефералы связаны с реферером и реферируемым.

### Индексы:
- telegram_id в users для быстрого поиска.
- user_id в subscriptions, devices, payments для фильтрации.
- created_at в logs для временных запросов.

Redis используется для кэширования JWT, сессий и временных данных.