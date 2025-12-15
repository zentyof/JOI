# Дизайн мобильного приложения JOIvpn для Android

Приложение на Kotlin + Jetpack Compose, использует VpnService для VPN.

## Архитектура:
- **MVVM**: ViewModels, Compose для UI.
- **VpnService**: Для создания VPN-подключения.
- **Xray Core**: Интегрирован как библиотека для VLESS + Reality, обеспечивая обход DPI-блокировок в РФ.

## Основные экраны:
- **Login**: Авторизация через Telegram или token.
- **Home**: VPN toggle, сервер, статус.
- **Servers**: Список с ping, выбор.
- **Subscription**: Управление подпиской.
- **Devices**: Активные устройства.
- **Settings**: Always-on, Split tunneling, уведомления.

## Функционал:
- **VPN Toggle**: Управление подключением.
- **Автовыбор**: Лучший сервер.
- **QR-сканер**: Импорт конфигураций.
- **Always-on VPN**: Постоянное подключение.
- **Split Tunneling**: Исключение apps из VPN.
- **Background**: VPN в фоне, уведомления о статусе.
- **Push**: Уведомления.

## Технические детали:
- **VpnService**: Создает VPN-интерфейс, маршрутизация через Xray.
- **Xray Integration**: Конфигурация из API.
- **Permissions**: VPN, notifications, camera для QR.
- **Security**: Шифрование, fingerprint.

## Google Play:
- Описание: "Secure & Private Internet Connection".
- Избегать блокировок.
- Требования: Android 8+, VPN permission.

Приложение предоставляет надежный VPN на Android.