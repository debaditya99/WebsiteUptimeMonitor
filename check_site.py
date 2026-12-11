import os
import platform
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

URL = os.getenv("TARGET_URL")
NTFY_TOPIC = os.getenv("NTFY_TOPIC", "")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "30"))
TIMEOUT = int(os.getenv("TIMEOUT", "15"))
ERROR_TEXT = os.getenv("ERROR_TEXT", "Error code 522")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def send_phone_notification(title, message):
    if not NTFY_TOPIC:
        return
    try:
        req = urllib.request.Request(
            f"https://ntfy.sh/{NTFY_TOPIC}",
            data=message.encode("utf-8"),
            headers={
                "Title": title,
                "Priority": "high",
                "Tags": "white_check_mark",
            },
            method="POST",
        )
        urllib.request.urlopen(req, timeout=10)
    except Exception as e:
        print(f"Failed to send phone notification: {e}")


def send_desktop_notification(title, message):
    system = platform.system()
    try:
        if system == "Windows":
            ps_cmd = (
                f'Add-Type -AssemblyName System.Windows.Forms; '
                f'[System.Windows.Forms.MessageBox]::Show("{message}", "{title}")'
            )
            subprocess.run(["powershell", "-Command", ps_cmd], check=False)
        elif system == "Darwin":
            script = f'display notification "{message}" with title "{title}" sound name "Glass"'
            subprocess.run(["osascript", "-e", script], check=False)
        elif system == "Linux":
            subprocess.run(["notify-send", title, message], check=False)
    except Exception:
        pass
    print("\a" * 3)


def check_url():
    req = urllib.request.Request(URL, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
            status = response.getcode()
            body = response.read().decode("utf-8", errors="ignore")
            if status < 400 and (not ERROR_TEXT or ERROR_TEXT not in body):
                return True, f"HTTP {status} (UP)"
            return False, f"HTTP {status} (Still showing error)"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code} ({e.reason})"
    except urllib.error.URLError as e:
        return False, f"Connection error ({e.reason})"
    except Exception as e:
        return False, f"Error ({e})"


def main():
    if not URL:
        print("Error: TARGET_URL is not set. Create a .env file from .env.example.")
        sys.exit(1)

    print(f"Monitoring {URL} every {CHECK_INTERVAL} seconds... (Press Ctrl+C to stop)\n")
    try:
        while True:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            is_up, message = check_url()
            print(f"[{timestamp}] {message}")

            if is_up:
                print("\n✅ Site is back online!")
                send_phone_notification("Site is UP!", f"{URL} is back online.")
                send_desktop_notification("Site Monitor", f"{URL} is back online!")
                break

            time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        print("\nStopped by user.")


if __name__ == "__main__":
    main()