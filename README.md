# APEX — Elite Marketing AI

Локальный AI-чат на Python с Gemini API. Cyberpunk UI. CMO-level маркетинговый стратег.

## Быстрый старт

**1. Клонируй / открой в VSCode**

**2. Установи зависимости**
```bash
pip install -r requirements.txt
```

**3. Создай `.env` файл**
```bash
cp .env.example .env
```
Вставь свой Gemini API Key в `.env`:
```
GEMINI_API_KEY=your_api_key_here
```
Получить ключ: https://aistudio.google.com/app/apikey

**4. Запусти**
```bash
streamlit run app.py
```

Откроется `http://localhost:8501`

## Структура

```
chat_bot/
├── app.py               # UI + логика чата
├── services/
│   └── gemini.py        # Gemini API клиент
├── .env                 # API ключ (не в git)
├── .env.example         # Шаблон
├── requirements.txt
└── README.md
```

## Модели

По умолчанию: `gemini-2.0-flash` (быстрая)

Сменить модель в `.env`:
```
GEMINI_MODEL=gemini-1.5-pro
```
