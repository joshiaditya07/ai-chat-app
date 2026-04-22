# 🤖 AI Chat App

A full-stack AI chat application built with Django and powered by OpenRouter API.

## 🚀 Setup Instructions

### 1. Clone the repository
git clone <your-repo-url>
cd ai-chat-app

### 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

### 3. Install dependencies
pip install django requests python-dotenv

### 4. Get a free API key
- Go to https://openrouter.ai
- Sign up for a free account
- Go to https://openrouter.ai/keys
- Create a new API key and copy it

### 5. Add your API key
- Create a `.env` file in the project root
- Add your key:
  OPENROUTER_API_KEY=your-openrouter-key-here

### 6. Run migrations
python manage.py migrate

### 7. Run the server
python manage.py runserver

### 8. Open in browser
http://127.0.0.1:8000

## 🛠️ Built With
- Django
- OpenRouter API (openai/gpt-oss-120b free model)
- HTML/CSS/JS

## ✨ Features
- Real time AI chat
- Beautiful dark UI
- Typing indicator
- Error handling
- Works on any browser

## 📝 Notes
- The app uses a free AI model from OpenRouter
- Free tier has rate limits so wait a few seconds between messages
- No login required, just open and chat!
- Never commit your `.env` file or real API keys to GitHub