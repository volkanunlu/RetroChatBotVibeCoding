# RetroBot 95 🕹️

1990'larda takılıp kalmış, kendini 1995 yılında sanan eğitim amaçlı bir sohbet botu.
Google Gemini API kullanır, arayüzü 90'lar web sitelerine benzer.

## Teknolojiler
- **Backend:** Python + FastAPI
- **LLM:** Google Gemini API
- **Frontend:** Düz HTML + CSS + JavaScript (retro 90'lar tasarımı)

## Kurulum

1. Bağımlılıkları kur (venv zaten hazır):
   ```bash
   .venv/bin/pip install -r requirements.txt
   ```

2. API anahtarını ayarla. `.env.example` dosyasını `.env` olarak kopyala ve
   Gemini API anahtarını yaz:
   ```bash
   cp .env.example .env
   ```
   `.env` içindeki `GEMINI_API_KEY` değerini kendi anahtarınla değiştir.

## Çalıştırma

```bash
.venv/bin/uvicorn main:app --reload
```

Ardından tarayıcıdan aç: http://127.0.0.1:8000

## Proje Yapısı
```
main.py            → FastAPI backend, Gemini'ye istek atar + arayüzü sunar
requirements.txt   → Python bağımlılıkları
.env               → API anahtarı (gizli, git'e girmez)
static/
  index.html       → 90'lar tarzı sohbet arayüzü
  style.css        → Retro stil
  script.js        → Sohbet mantığı (fetch ile /api/chat çağırır)
```

## Botun Kişiliği
Bot `main.py` içindeki `SYSTEM_PROMPT` ile şekillenir: her zaman Türkçe konuşur,
1995'ten sonrasını bilmez, cevaplarını dial-up internet / disket / Windows 95
bakış açısıyla verir. Kişiliği değiştirmek için o metni düzenlemen yeterli.
