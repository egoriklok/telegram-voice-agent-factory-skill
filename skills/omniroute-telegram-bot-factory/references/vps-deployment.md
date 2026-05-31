# VPS Deployment Reference

Target: Ubuntu 22.04 or 24.04 VPS with SSH access, public domain, nginx, certbot, systemd, Python, Node, ffmpeg, and git.

## Inputs

Required from the form or operator:

- VPS host and SSH user.
- Target app directory.
- Domain for HTTPS.
- Telegram bot token.
- OmniRoute base URL, model, and API key.
- Mini App public URL.
- Monetization decision and amounts when enabled.

## Bootstrap

Run as a deploy-capable user:

```bash
sudo apt-get update
sudo apt-get install -y git python3 python3-venv python3-pip nodejs npm ffmpeg nginx certbot python3-certbot-nginx
sudo mkdir -p /opt/<service-name>
sudo chown -R "$USER":"$USER" /opt/<service-name>
git clone <target-repo-url> /opt/<service-name>
cd /opt/<service-name>
scripts/setup.sh
cd miniapp && npm ci && npm run build && cd ..
cp .env.example .env
```

Edit `.env` on the VPS. Never commit it.

## Environment

Minimum runtime variables:

```env
TELEGRAM_BOT_TOKEN=<secret>
TELEGRAM_BOT_USERNAME=<bot_username>
OMNIROUTE_BASE_URL=<url>
OMNIROUTE_MODEL=<model>
OMNIROUTE_API_KEY=<secret>
MINIAPP_ENABLED=1
MINIAPP_HOST=127.0.0.1
MINIAPP_PORT=20132
MINIAPP_PUBLIC_URL=https://<domain>/miniapp/
```

If monetization is enabled:

```env
PAID_FEATURES_ENABLED=1
DONATION_STAR_AMOUNTS=10,25,50
```

## systemd Service

Use a system service for unattended VPS operation:

```ini
[Unit]
Description=Telegram Voice OmniRoute Bot
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=/opt/<service-name>
Environment=PYTHONUNBUFFERED=1
ExecStart=/opt/<service-name>/.venv/bin/python -m cjm_voice_bot
Restart=always
RestartSec=5
User=<deploy-user>

[Install]
WantedBy=multi-user.target
```

Install and start:

```bash
sudo cp <service-name>.service /etc/systemd/system/<service-name>.service
sudo systemctl daemon-reload
sudo systemctl enable --now <service-name>.service
sudo systemctl status <service-name>.service --no-pager
```

## nginx HTTPS Proxy

Example:

```nginx
server {
    server_name <domain>;

    location /miniapp/ {
        proxy_pass http://127.0.0.1:20132/miniapp/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Then:

```bash
sudo nginx -t
sudo systemctl reload nginx
sudo certbot --nginx -d <domain>
curl -I https://<domain>/miniapp/
```

## Verification

Must prove:

- `python -m pytest -q` passes.
- `miniapp npm run build` passes.
- `systemctl is-active <service-name>` returns `active`.
- `curl -I https://<domain>/miniapp/` returns HTTP 200/301/302.
- Telegram bot responds to `/start`.
- Voice message creates an answer.
- `/finish` generates Mini App JSON, HTML, and Excel.
- Paid flow is visible and tested when enabled.
