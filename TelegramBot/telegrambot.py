import requests
def send_telegram_alert(message: str):
    bot_token = 'Your_BOT_TOKEN'
    chat_id = 'Your_CHAT_ID'
    url = f'https://api.telegram.org/bot{bot_token}/sendMessage'

    payload = {
        'chat_id': chat_id,
        'text': message
    }

    try:
        response = requests.post(url, data=payload)
        if response.status_code != 200:
            print(f"❌ Failed to send Telegram message: {response.text}")
        else:
            print("✅ Telegram alert sent!")
    except Exception as e:
        print(f"❌ Error sending Telegram message: {e}")

send_telegram_alert("🚨 ALERT: A kid was detected inside the locked car!")