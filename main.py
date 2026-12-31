

import os
import json
import urllib.request
import urllib.error

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHANNEL_ID = "@DealsIndiaRadar"

def send_test_message():
    if not BOT_TOKEN:
        print("ERROR: Telegram Bot Token is missing.")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHANNEL_ID,
        "text": (
            "🎯 DEALS INDIA\n\n"
            "नमस्ते! हमारा Smart Deals Engine "
            "सफलतापूर्वक शुरू हो गया है।\n\n"
            "जल्द ही यहां बेहतरीन और चुनिंदा "
            "ऑनलाइन डील्स मिलेंगी।\n\n"
            "Only the best deals. No spam! 🚀"
        )
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8"))

        if result.get("ok"):
            print("SUCCESS: Test message sent to Deals India!")
        else:
            print("Telegram rejected the message.")

    except urllib.error.HTTPError as error:
        print(f"Telegram API error: HTTP {error.code}")
    except Exception as error:
        print(f"Error: {type(error).__name__}")


if __name__ == "__main__":
    send_test_message()
