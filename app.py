import os, requests
from flask import Flask, request, jsonify

app = Flask(__name__)
TOKEN = os.environ["BOT_TOKEN"]
SECRET = os.environ["WEBHOOK_SECRET"]
CHANNEL = os.environ.get("PUBLIC_CHANNEL", "https://t.me/TRADINGQUEEN7")
YOUTUBE = os.environ.get("YOUTUBE ki_URL", "https://youtube.com/@tradingofficialqueen?si=j0RUzbNlvFP1MmvZ")
REGISTER = os.environ.get("REGISTRATION_URL", "https://broker-qx.pro/sign-up/?lid=1260099")
ADMIN = os.environ.get("ADMIN_URL", "https://t.me/TRADINGQUEEN7")
API = f"https://api.telegram.org/bot{TOKEN}"

def tg(method, data):
    r = requests.post(f"{API}/{method}", json=data, timeout=20)
    r.raise_for_status()
    return r.json()

def menu():
    return {"inline_keyboard": [
        [{"text":"PUBLIC CHANNEL","url":CHANNEL}],
        [{"text":"BQ VIP MEMBERSHIP","callback_data":"vip"},{"text":"BQ PRIME MEMBERSHIP","callback_data":"prime"}],
        [{"text":"FREE TRADING LEARNING","callback_data":"learn"}],
        [{"text":"YOUTUBE","url":YOUTUBE}],
        [{"text":"CONTACT ADMIN","url":ADMIN}]
    ]}

def send(chat, text, markup=None):
    p={"chat_id":chat,"text":text}
    if markup: p["reply_markup"]=markup
    tg("sendMessage",p)

@app.get("/")
def health():
    return jsonify(status="ok", service="Binary Queen Telegram Bot")

@app.post("/"+SECRET)
def webhook():
    u=request.get_json(silent=True) or {}
    if "message" in u:
        m=u["message"]; chat=m["chat"]["id"]; txt=m.get("text","")
        if txt.startswith("/start"):
            send(chat,"BINARY QUEEN OFFICIAL\n\nQUOTEX TRADING COMMUNITY\nTrading education, market discussions and community support.\n\nChoose an option:",menu())
        elif txt.startswith("/help"):
            send(chat,"Send /start to open the menu.",menu())
        else:
            send(chat,"Please choose an option below. Send /start to reopen the menu.",menu())
    elif "callback_query" in u:
        q=u["callback_query"]; data=q.get("data",""); chat=q["message"]["chat"]["id"]
        tg("answerCallbackQuery",{"callback_query_id":q["id"]})
        if data=="vip":
            msg=("BQ VIP MEMBERSHIP\n\n1 trading session per day\nPersonal helpline support\nExclusive strategy discussions\nDaily market analysis and OTC discussions\n\nTo request access, register using the link and send your Trader ID to the admin for manual review. Suggested broker account funding: $20. This is broker funding, not a membership fee. Trading involves risk; no profit is guaranteed.")
            kb={"inline_keyboard":[[{"text":"BROKER REGISTRATION","url":REGISTER}],[{"text":"CONTACT ADMIN","url":ADMIN}],[{"text":"MAIN MENU","callback_data":"home"}]]}
            send(chat,msg,kb)
        elif data=="prime":
            msg=("BQ PRIME MEMBERSHIP\n\n2 trading sessions per day\nPersonal call support\nRecovery guidance session\nDirect admin support\nPersonal guidance and advanced market analysis\n\nTo request access, register using the link and send your Trader ID to the admin for manual review. Suggested broker account funding: $100. This is broker funding, not a membership fee. Trading involves risk; recovery or profit is not guaranteed.")
            kb={"inline_keyboard":[[{"text":"BROKER REGISTRATION","url":REGISTER}],[{"text":"CONTACT ADMIN","url":ADMIN}],[{"text":"MAIN MENU","callback_data":"home"}]]}
            send(chat,msg,kb)
        elif data=="learn":
            kb={"inline_keyboard":[[{"text":"WATCH YOUTUBE","url":YOUTUBE}],[{"text":"MAIN MENU","callback_data":"home"}]]}
            send(chat,"FREE QUOTEX TRADING LEARNING\n\nVisit our YouTube channel for educational videos. Trading involves risk; learn first and trade responsibly.",kb)
        elif data=="home":
            send(chat,"BINARY QUEEN OFFICIAL\n\nChoose an option:",menu())
    return jsonify(ok=True)

if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT","10000")))
