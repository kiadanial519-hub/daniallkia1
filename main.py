from fastapi import FastAPI, Request
import requests

TOKEN = "BOT_TOKEN"
ADMIN_CHAT_ID = "daniallkia1"

BALE_API = f"https://tapi.bale.ai/bot{TOKEN}"

app = FastAPI()

user_state = {}
user_data = {}

def send_message(chat_id, text):
    requests.post(f"{BALE_API}/sendMessage", json={
        "chat_id": chat_id,
        "text": text
    })

@app.post("/webhook")
async def webhook(req: Request):
    data = await req.json()

    if "message" not in data:
        return {"ok": True}

    message = data["message"]
    chat_id = message["chat"]["id"]
    text = message.get("text", "")

    if text == "/start":
        user_state[chat_id] = "problem"
        send_message(chat_id, "سلام 👋\nمشکل خود را بنویسید.")
        return {"ok": True}

    state = user_state.get(chat_id)

    if state == "problem":
        user_data[chat_id] = {"problem": text}
        user_state[chat_id] = "phone"
        send_message(chat_id, "شماره تماس خود را بفرستید.")
        return {"ok": True}

    if state == "phone":
        phone = text
        problem = user_data[chat_id]["problem"]

        admin_text = f"درخواست جدید\n\nشماره: {phone}\n\nمشکل:\n{problem}"

        send_message(ADMIN_CHAT_ID, admin_text)
        send_message(chat_id, "✅ درخواست ثبت شد.")

        user_state.pop(chat_id)
        user_data.pop(chat_id)

    return {"ok": True}
