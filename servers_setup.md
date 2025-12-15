# Настройка VPN-серверов JOIvpn

## Требования
- Ubuntu 22.04 VPS (DigitalOcean, AWS, etc.)
- Root доступ
- Домены для Reality

## Установка Xray Core

```bash
wget https://github.com/XTLS/Xray-core/releases/latest/download/Xray-linux-64.zip
unzip Xray-linux-64.zip
sudo mv xray /usr/local/bin/
sudo mkdir /etc/xray
```

## Конфигурация Xray (VLESS + Reality) для обхода блокировок в РФ

Для пользователей в РФ, где действует глубокая инспекция пакетов (DPI), VLESS + Reality эффективно маскирует VPN-трафик под обычный HTTPS, позволяя обходить блокировки Instagram, TikTok, YouTube и других сервисов.

Выберите серверы за пределами РФ (например, в Нидерландах, Германии) с реальными доменами (dest) для маскировки.

Создать /etc/xray/config.json:

```json
{
  "inbounds": [
    {
      "port": 443,
      "protocol": "vless",
      "settings": {
        "clients": [
          {
            "id": "uuid-here",
            "flow": "xtls-rprx-vision"
          }
        ],
        "decryption": "none"
      },
      "streamSettings": {
        "network": "tcp",
        "security": "reality",
        "realitySettings": {
          "dest": "www.cloudflare.com:443",  // Реальный домен для маскировки
          "serverNames": ["www.cloudflare.com"],
          "privateKey": "private-key-here",
          "shortIds": ["short-id"]
        }
      }
    }
  ],
  "outbounds": [
    {
      "protocol": "freedom",
      "settings": {}
    }
  ]
}
```

### Генерация ключей Reality
```bash
xray x25519
# Используйте public key в serverNames, private key в config.
```

### Тестирование
- Подключитесь к серверу из РФ.
- Проверьте доступ к заблокированным сайтам (instagram.com, tiktok.com, youtube.com).
- Если блокировки сильные, используйте разные dest домены (google.com, amazon.com).

### Альтернатива: OpenVPN
Если Reality не работает, добавьте OpenVPN inbound:
```json
{
  "port": 1194,
  "protocol": "shadowsocks",  // Или OpenVPN
  // config
}
```
Но VLESS + Reality предпочтительнее для скорости и обхода.

## Сервис systemd

```bash
sudo tee /etc/systemd/system/xray.service > /dev/null <<EOF
[Unit]
Description=Xray
After=network.target

[Service]
ExecStart=/usr/local/bin/xray run -c /etc/xray/config.json
Restart=on-failure

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl enable xray
sudo systemctl start xray
```

## Мониторинг
- Установить Prometheus для метрик нагрузки.
- Интегрировать с backend для авто-добавления серверов.

## Безопасность
- Firewall: только 443 открыт.
- Обновления: sudo apt update && sudo apt upgrade

Для масштабирования использовать Terraform для provisioning.