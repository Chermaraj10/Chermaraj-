# 🤖 ShopEase Customer Support Chatbot

A professional AI-powered customer support chatbot built with **Python Flask** and **Google Gemini API**.

---

## 📁 Project Structure

```
chatbot/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── data/
│   ├── faq.json            # FAQ knowledge base
│   └── orders.json         # Mock order database
├── templates/
│   └── index.html          # Chat UI
└── static/
    ├── css/style.css       # Styles
    └── js/chat.js          # Frontend logic
```

---

## 🚀 Setup & Run

### Step 1 — Get a Free Gemini API Key
1. Go to: https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key" → Copy it

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Set Your API Key

**Option A — Environment variable (recommended):**
```bash
# Windows
set GEMINI_API_KEY=your_key_here

# Mac/Linux
export GEMINI_API_KEY=your_key_here
```

**Option B — Edit app.py directly:**
```python
GEMINI_API_KEY = "your_key_here"   # Line 12 in app.py
```

### Step 4 — Run the App
```bash
python app.py
```

Open your browser: **http://localhost:5000**

---

## ✨ Features

- 💬 AI-powered chat using Google Gemini 1.5 Flash (free tier)
- 📦 Order tracking with mock database (try ORD-1001 to ORD-1005)
- ❓ FAQ answering from knowledge base
- 🔄 Multi-turn conversation memory (last 10 messages)
- ⚡ Quick action buttons in sidebar
- 🌑 Beautiful dark-themed UI
- 📱 Responsive design

---

## 🧠 How It Works

1. User sends a message via the chat UI
2. Flask receives it at `/chat` endpoint
3. The message + conversation history is sent to Gemini API
4. Gemini uses the system prompt (containing FAQ + orders) to respond
5. Response is streamed back to the browser

---

## 🔧 Customization

- **Add FAQs**: Edit `data/faq.json`
- **Add orders**: Edit `data/orders.json`
- **Change store name/policies**: Edit `SYSTEM_PROMPT` in `app.py`
- **Change AI behavior**: Modify the system prompt

---

## 📊 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python + Flask |
| AI | Google Gemini 1.5 Flash |
| Frontend | HTML + CSS + Vanilla JS |
| Data | JSON files |

---

## 🎯 For Zoho Interview

**Explain it as:**
> "I built a full-stack AI customer support chatbot using Python Flask as the backend and Google Gemini API for natural language understanding. It features multi-turn conversation memory, an FAQ knowledge base, real-time order tracking, and a professional dark-themed web UI. The system prompt engineering ensures the AI stays on-topic and gives accurate answers from our data."

**Key talking points:**
- REST API design (Flask routes)
- Session management
- Prompt engineering
- JSON data handling
- Frontend-backend communication with fetch API
