import telebot
import requests
import time

# আপনার সব সঠিক তথ্য এখানে বসানো আছে, কোনো এডিট লাগবে না
BOT_TOKEN = "8287589351:AAH_ENMT3Od1sQ2vttLUBgsIhaKuPBzC9ho"
CHAT_ID = "-1003607510758"
API_TOKEN = "f3-Ydn5PUTxHTg=="

bot = telebot.TeleBot(BOT_TOKEN)

def check_and_send_otp():
    last_sent_otp = None
    print("Bot is running...")
    while True:
        try:
            url = f"https://flysms.xyz/api/v2?action=getOrders&api_key={API_TOKEN}"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                if data and isinstance(data, list):
                    latest_order = data[0]
                    otp_code = latest_order.get('sms', 'No SMS yet')
                    if otp_code != last_sent_otp and otp_code != 'No SMS yet':
                        message = f"📌 New OTP Received:\n\n💬 Code: {otp_code}\n👤 Owner: JAHANGIR"
                        bot.send_message(CHAT_ID, message)
                        last_sent_otp = otp_code
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(10)

if __name__ == "__main__":
    check_and_send_otp()
