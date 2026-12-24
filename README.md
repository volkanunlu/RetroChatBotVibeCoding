# RetroBot 95 🕹️

Kendini 1995'te sanan bir sohbet botu. Tek tuşla 2030'a geçip NEXUS adlı bir yapay zekâ asistanına dönüşür. Claude Code ile denediğim küçük bir vibe coding projesi.

*A Turkish-speaking chatbot that believes it is 1995. One button switches it to an assistant from 2030. A small experiment built with Claude Code.*

## İki mod

| Mod | Kişilik | Arayüz |
| --- | --- | --- |
| **RetroBot (1995)** | Disket, çevirmeli internet ve Windows 95 dünyasında yaşar, sonrasını bilmez | 90'lar web sitesi |
| **NEXUS (2030)** | Holografik ekranlardan ve kuantum işlemcilerden bahseder | Fütüristik |

Kişilikler `main.py` içindeki `RETRO_PROMPT` ve `FUTURE_PROMPT` metinleriyle belirlenir.

## Teknolojiler

Python, FastAPI, Google Gemini API, düz HTML, CSS ve JavaScript.

## Çalıştırma

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
```

`.env` içindeki `GEMINI_API_KEY` değerine kendi anahtarını yaz, sonra:

```bash
.venv/bin/uvicorn main:app --reload
```

Tarayıcıda http://127.0.0.1:8000 adresini aç.
