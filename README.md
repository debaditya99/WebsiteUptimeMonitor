```markdown
# 📡 Site Uptime Monitor

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-1%20minimal-brightgreen)](#quick-start)
[![Notifications](https://img.shields.io/badge/Alerts-Phone%20%26%20Desktop-orange)](#features)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

> **Stop hitting F5.** Let Python watch a down website for you and ping your phone the second it comes back online.

A lightweight, zero-bloat Python monitor designed to watch stubbornly offline URLs (including Cloudflare `522` / `52x` timeouts) on a loop. The moment the site recovers, it fires an instant push notification to your phone via [ntfy.sh](https://ntfy.sh), triggers a native desktop alert, and exits cleanly.

---

## ✨ Features

* **Instant Phone Alerts:** Push notifications straight to iOS or Android via `ntfy.sh`—no accounts, API keys, or paid plans required.
* **Native Desktop Alerts:** Cross-platform popups and sound alerts for Windows, macOS, and Linux.
* **Smart Error Detection:** Checks both HTTP status codes *and* optional HTML body text (catches soft error pages like Cloudflare `Error code 522`).
* **Git-Safe Configuration:** All settings live in a local `.env` file so your target URLs and private notification topics stay off GitHub.
* **Rate-Limit Friendly:** Configurable polling interval and request timeout to avoid triggering WAF/Cloudflare blocks.

---

## 🚀 Quick Start

### 1. Clone & install
```bash
git clone [https://github.com/your-username/site-uptime-monitor.git](https://github.com/your-username/site-uptime-monitor.git)
cd site-uptime-monitor
pip install -r requirements.txt

```

### 2. Set up phone notifications *(optional, takes 30 seconds)*

1. Install the free **ntfy** app on [iOS](https://apps.apple.com/app/ntfy/id1625396347) or [Android](https://play.google.com/store/apps/details?id=io.heckel.ntfy).
2. Tap **+** and subscribe to a unique, hard-to-guess topic name (e.g., `site-alert-9482`).

### 3. Configure `.env`

Copy the example template and add your details:

```bash
cp .env.example .env

```

*(On Windows Command Prompt, run `copy .env.example .env`.)*

### 4. Run it

```bash
python check_site.py

```

*(Use `python3 check_site.py` on macOS/Linux if needed. Press `Ctrl + C` to stop anytime.)*

---

## ⚙️ Configuration

Edit your local `.env` file to customize behavior:

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `TARGET_URL` | **Yes** | — | Full URL to monitor (e.g., `https://example.com`). |
| `NTFY_TOPIC` | No | `""` | Your unique `ntfy.sh` topic name. Leave blank to disable phone alerts. |
| `CHECK_INTERVAL` | No | `30` | Seconds between checks (keep `>= 15` to avoid rate limits). |
| `TIMEOUT` | No | `15` | Seconds before a single request times out. |
| `ERROR_TEXT` | No | `Error code 522` | Optional text in the HTML body that signals the site is still down. |

---

## 🖥️ Example Output

```text
Monitoring [https://example.com](https://example.com) every 30 seconds... (Press Ctrl+C to stop)

[2026-12-11 13:05:00] HTTP 522 (Connection timed out)
[2026-12-11 13:05:30] HTTP 522 (Connection timed out)
[2026-12-11 13:06:00] HTTP 200 (UP)

✅ Site is back online!

```

---

## 🔒 Privacy Note

Anyone who knows your `ntfy.sh` topic name can view or publish to it. Treat `NTFY_TOPIC` like a password—use a random string and never commit your `.env` file (`.gitignore` already excludes it).

---

## 🤝 Contributing

Ideas, bug fixes, and pull requests are welcome. Feel free to open an issue if you want to add support for Slack, Discord, or email webhooks.

```

```