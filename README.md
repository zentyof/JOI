# JOIvpn

Коммерческий VPN-сервис с Telegram-ботом, Backend API и мобильными приложениями. Обеспечивает обход DPI-блокировок в РФ для свободного доступа к Instagram, TikTok, YouTube и всей сети интернет.

## Структура проекта

- `joivpn-backend/` - FastAPI backend
- `joivpn-bot/` - Telegram-бот на aiogram
- `joivpn-miniapp/` - Telegram Mini App (HTML/CSS/JS) для управления VPN через v2raytun

## Запуск

### Требования
- Docker и Docker Compose
- Telegram Bot Token (получить у @BotFather)
- VPS для VPN-серверов (Ubuntu 22.04)

### Шаги запуска
1. Клонируйте репозиторий.
2. Скопируйте `.env.example` в `.env` в `joivpn-backend` и `joivpn-bot`, заполните значения.
3. Запустите локально: `docker-compose up --build`
4. Для продакшена: Разверните на сервере, настройте Nginx, домены.
5. Настройте VPN-сервера по инструкции в `servers_setup.md`.
6. Создайте бота в Telegram, настройте webhook или polling.

### Тестирование
- Backend: `curl http://localhost:8000`
- Bot: Отправьте /start в Telegram.
- Mini App: Откройте в Telegram через бота, используйте v2raytun для VPN.

### Продакшен
- Используйте Kubernetes для масштабирования.
- Настройте CI/CD по `cicd_plan.md`.
- Релиз по `release_recommendations.md`.

## Разработка

- Backend: `cd joivpn-backend && pip install -r requirements.txt && uvicorn app.main:app`
- Bot: `cd joivpn-bot && pip install -r requirements.txt && python bot/main.py`
- Mini App: Откройте index.html в браузере или разместите на сервере.

## Документация

- [Архитектура](architecture.md)
- [ER-диаграмма](er_diagram.md)
- [API спецификация](api_spec.md)
- [Примеры кода](examples.md)
- [Рекомендации по релизу](release_recommendations.md)