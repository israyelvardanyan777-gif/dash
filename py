import telebot
import requests
import time

# Քո բոտի token
BOT_TOKEN = "7359483856:AAHnS-E4_0wYFnoFidbxYMsXWpjzuD_qZ1g"
CHAT_ID = "8187899888"

# Dash հասցե, որին հետևելու ես
ADDRESS = "XrRtpHgnK8bfoVVeb6B3Qfp2EGY27wjCm4"

# BlockCypher API
API_URL = f"https://api.blockcypher.com/v1/dash/main/addrs/{ADDRESS}"

bot = telebot.TeleBot(BOT_TOKEN)

def get_dash_info():
    try:
        r = requests.get(API_URL)
        r.raise_for_status()
        data = r.json()

        balance = data.get("balance", 0) / 1e8  # satoshi → Dash
        tx_count = data.get("n_tx", 0)

        return balance, tx_count
    except Exception as e:
        return None, str(e)

def main_loop():
    bot.send_message(
        CHAT_ID,
        f"🔎 Սկսեցի հետևել հասցեին `{ADDRESS}`\n\n"
        f"📡 Blockchain link: https://live.blockcypher.com/dash/address/{ADDRESS}/",
        parse_mode="Markdown"
    )

    last_tx_count = None

    while True:
        balance, tx_count = get_dash_info()

        if balance is None:
            bot.send_message(CHAT_ID, f"⚠️ Սխալ ստանալու ժամանակ:\n`{tx_count}`", parse_mode="Markdown")
        else:
            if last_tx_count is None:
                last_tx_count = tx_count

            if tx_count > last_tx_count:
                bot.send_message(
                    CHAT_ID,
                    f"✅ Նոր տրանզակցիա!\n\n💰 Մնացորդ: `{balance}` Dash\n"
                    f"🔗 [Դիտել Blockchain-ում](https://live.blockcypher.com/dash/address/{ADDRESS}/)",
                    parse_mode="Markdown"
                )
                last_tx_count = tx_count

        time.sleep(30)

if __name__ == "__main__":
    main_loop()
