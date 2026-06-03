from flask import Flask, render_template, request, jsonify, session
import google.generativeai as genai
import json
import os
import uuid
from datetime import datetime

app = Flask(__name__)
app.secret_key = "chatbot-secret-key-2024"

# ── Configure Gemini API ─────────────────────────────────────────────────────
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY_HERE")
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# ── Load FAQ data ─────────────────────────────────────────────────────────────
with open("data/faq.json", "r") as f:
    FAQ_DATA = json.load(f)

# ── Load mock orders ──────────────────────────────────────────────────────────
with open("data/orders.json", "r") as f:
    ORDERS_DATA = json.load(f)

# ── System prompt for the AI ──────────────────────────────────────────────────
SYSTEM_PROMPT = """You are ShopBot, a friendly and professional customer support assistant for ShopEase — an online e-commerce store.

Your personality:
- Warm, helpful, and concise
- Professional but approachable
- Always offer a solution or next step

You help customers with:
1. Order tracking and status updates
2. Return and refund policies
3. Product information and recommendations
4. Shipping and delivery questions
5. Account and payment issues
6. General FAQs

Store policies:
- Returns accepted within 30 days of delivery
- Free shipping on orders above ₹500
- Standard delivery: 3-5 business days
- Express delivery: 1-2 business days (₹99 extra)
- Refunds processed within 5-7 business days
- Customer support available 9 AM - 9 PM IST

FAQ Knowledge Base:
{faq_context}

If a customer asks about their order and provides an order ID, look it up from this data:
{order_context}

Rules:
- Keep responses under 100 words unless detailed explanation is needed
- Always end with a helpful follow-up offer
- If you cannot resolve something, escalate: "I'll connect you with a human agent"
- Never make up order details not in the data provided
- Respond in the same language the customer uses
"""

conversation_history = {}

def get_faq_context():
    lines = []
    for item in FAQ_DATA["faqs"]:
        lines.append(f"Q: {item['question']}\nA: {item['answer']}")
    return "\n\n".join(lines)

def get_order_context():
    lines = []
    for order in ORDERS_DATA["orders"]:
        lines.append(
            f"Order #{order['id']}: {order['product']} | Status: {order['status']} | "
            f"Customer: {order['customer']} | Date: {order['date']} | Amount: ₹{order['amount']}"
        )
    return "\n".join(lines)

def get_ai_response(session_id, user_message):
    if session_id not in conversation_history:
        conversation_history[session_id] = []

    history = conversation_history[session_id]

    system = SYSTEM_PROMPT.format(
        faq_context=get_faq_context(),
        order_context=get_order_context()
    )

    # Build full prompt with history
    messages = []
    for msg in history[-10:]:  # keep last 10 turns
        messages.append({"role": msg["role"], "parts": [msg["content"]]})
    messages.append({"role": "user", "parts": [user_message]})

    chat = model.start_chat(history=[
        {"role": m["role"], "parts": m["parts"]} for m in messages[:-1]
    ])

    full_prompt = f"{system}\n\nUser: {user_message}"
    if len(history) == 0:
        response = chat.send_message(full_prompt)
    else:
        response = chat.send_message(user_message)

    ai_reply = response.text

    # Save to history
    conversation_history[session_id].append({"role": "user", "content": user_message})
    conversation_history[session_id].append({"role": "model", "content": ai_reply})

    return ai_reply

@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    session_id = session.get("session_id", str(uuid.uuid4()))

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    try:
        reply = get_ai_response(session_id, user_message)
        return jsonify({
            "reply": reply,
            "timestamp": datetime.now().strftime("%I:%M %p")
        })
    except Exception as e:
        return jsonify({
            "reply": "Sorry, I'm having trouble connecting right now. Please try again in a moment.",
            "timestamp": datetime.now().strftime("%I:%M %p"),
            "error": str(e)
        })

@app.route("/reset", methods=["POST"])
def reset():
    session_id = session.get("session_id")
    if session_id in conversation_history:
        del conversation_history[session_id]
    session["session_id"] = str(uuid.uuid4())
    return jsonify({"status": "reset"})

@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    for order in ORDERS_DATA["orders"]:
        if order["id"].lower() == order_id.lower():
            return jsonify(order)
    return jsonify({"error": "Order not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
