import os
import requests
from flask import Flask, request

app = Flask(__name__)

# بيانات البوت والمجموعة الخاصة بك
TOKEN = "8349280170:AAH8OSgPqrRnUAuaCm6SBzhAoNO1UCLqJ4A"
CHAT_ID = "-1003701903332"


@app.route("/", methods=["GET"])
def home():
  return "MikroTik Bot Service is Running!"


@app.route("/notify", methods=["POST", "GET"])
def notify():
  # استقبال الرسالة القادمة من الميكروتك أو الرابط
  message = request.args.get("msg") or request.form.get("msg")

  if not message:
    message = "⚠️ تنبيه جديد من شبكة الميكروتك (بدون نص محدد)"

  # رابط إرسال الرسالة عبر تليجرام
  url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
  payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"}

  try:
    response = requests.post(url, json=payload)
    if response.status_code == 200:
      return "Message sent successfully!", 200
    else:
      return f"Failed to send: {response.text}", 400
  except Exception as e:
    return f"Error: {str(e)}", 500


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)
