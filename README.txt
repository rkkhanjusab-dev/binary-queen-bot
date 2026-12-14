BINARY QUEEN OFFICIAL BOT

Upload app.py and requirements.txt to a GitHub repository.

Render Web Service settings:
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app

Environment Variables:
BOT_TOKEN = NEW token from BotFather (keep private)
WEBHOOK_SECRET = a long random letters/numbers string
PUBLIC_CHANNEL = https://t.me/TRADINGQUEEN7
YOUTUBE_URL = https://youtube.com/@tradingofficialqueen?si=j0RUzbNlvFP1MmvZ
REGISTRATION_URL = https://broker-qx.pro/sign-up/?lid=1260099
ADMIN_URL = https://t.me/TRADINGQUEEN7

After deployment, copy your Render URL, e.g. https://yourbot.onrender.com.
Set the webhook by opening:
https://api.telegram.org/bot<NEW_TOKEN>/setWebhook?url=https://<YOUR-RENDER-SERVICE>.onrender.com/<WEBHOOK_SECRET>

Important:
- Revoke the old token previously shared in chat with @BotFather using /revoke.
- Never share the new token or put it in app.py/GitHub. Enter it only in Render Environment Variables.
- ADMIN_URL temporarily points to the public channel; replace it with the correct admin chat link if different.
- The $20/$100 amounts are suggested broker account funding, not membership fees. Trading involves risk; no profits/recovery are guaranteed.
