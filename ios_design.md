# Дизайн мобильного приложения JOIvpn для iOS

Приложение построено на Swift + SwiftUI, использует Network Extension для VPN.

## Архитектура:
- **MVVM**: ViewModels для логики, SwiftUI для UI.
- **Network Extension**: Packet Tunnel Provider для VPN-подключения.
- **Xray Core**: Интегрирован как framework для VLESS + Reality, обеспечивая обход DPI-блокировок в РФ.

## Основные экраны:
- **Login**: Авторизация через Telegram Login Widget или access token из бота.
- **Home**: Статус VPN (ON/OFF), текущий сервер, скорость.
- **Servers**: Список серверов с ping, выбор.
- **Subscription**: Статус подписки, продление.
- **Devices**: Активные устройства, отключение.
- **Settings**: Kill Switch, Dark/Light mode, уведомления.

## Функционал:
- **VPN Toggle**: Кнопка ON/OFF, индикатор статуса.
- **Автовыбор сервера**: На основе ping.
- **QR-импорт**: Сканер для конфигураций из бота.
- **Kill Switch**: Блокировка трафика при отключении VPN.
- **Always-on VPN**: Опция для постоянного подключения.
- **Push-уведомления**: О статусе, окончании подписки.

## Технические детали:
- **Network Extension**: Создает TUN-интерфейс, маршрутизирует трафик через Xray.
- **Xray Integration**: Конфигурация из API, обновление ключей.
- **Background**: VPN работает в фоне, приложение управляет через extension.
- **Security**: Шифрование конфигов, device fingerprint.

## App Store:
- Описание: "Secure & Private Internet Connection".
- Избегать упоминаний обхода блокировок.
- Требования: iOS 15+, VPN entitlement.

Приложение обеспечивает seamless VPN-опыт на iOS.