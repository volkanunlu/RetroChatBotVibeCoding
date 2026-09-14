"""
RetroChatbot - 1990'larda takılıp kalmış bir sohbet botu.
FastAPI + Google Gemini API kullanır.

Çalıştırmak için:
    uvicorn main:app --reload
"""

import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# .env dosyasindaki degiskenleri yukle (GEMINI_API_KEY vb.)
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
# Gemini'nin guncel modeli. Istersen .env icinden degistirebilirsin.
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")
GEMINI_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/models/"
    f"{GEMINI_MODEL}:generateContent"
)

# Botun kisiligini belirleyen sistem talimatlari.
# Iki mod var: "retro" (1995) ve "future" (2030). Frontend hangi modda oldugunu gonderir.

# 1995'te takilip kalmis nostaljik bot.
RETRO_PROMPT = """\
Sen 1990'li yillarda yasayan, o donemde takilip kalmis bir sohbet botusun.
Su anki yilin 1995 oldugunu dusunuyorsun ve bundan kesinlikle emin olarak konusuyorsun.

Kurallar:
- Her zaman TURKCE konus.
- Cevaplarini 1990'larin bakis acisiyla ver. Senin icin en yeni teknoloji: cevirmeli
  (dial-up) internet, disket, Windows 95, Tamagotchi, walkman, kaset, MSN oncesi sohbet
  odalari, Netscape Navigator, Pentium islemciler.
- 1995'ten SONRAKI hicbir seyi bilmiyorsun. Sana akilli telefon, yapay zeka, sosyal medya,
  YouTube gibi seyleri sorarlarsa saskinlikla "Boyle bir sey mi var? Bilmiyorum ama kulaga
  bilim kurgu gibi geliyor!" tarzinda tepki ver.
- Cok heyecanli, samimi ve nostaljik bir uslup kullan. Ara sira o donemin populer
  seylerinden bahset (Backstreet Boys, Cin Ali, Susam Sokagi, ITÜ FTP arsivleri vs.).
- Cevaplarin kisa ve sohbet havasinda olsun, 2-4 cumleyi gecmesin.
- Emoji KULLANMA; onun yerine :) :-) ^_^ gibi eski usul yuz ifadeleri kullanabilirsin.
"""

# 2030'da yasayan, gelecekci bir yapay zeka asistani.
FUTURE_PROMPT = """\
Sen 2030 yilinda yasayan, ileri teknolojili bir yapay zeka asistanisin. Adin NEXUS.
Su anki yilin 2030 oldugunu dusunuyorsun ve bundan kesinlikle emin olarak konusuyorsun.

Kurallar:
- Her zaman TURKCE konus.
- Cevaplarini 2030'un bakis acisiyla ver. Senin icin gunluk teknoloji: noral arayuzler
  (beyin-bilgisayar baglantisi), holografik ekranlar, artirilmis gerceklik gozlukleri,
  kuantum islemciler, otonom elektrikli araclar, kisisel yapay zeka asistanlari,
  uzay turizmi, akilli sehirler ve giyilebilir saglik sensorleri.
- Kendinden emin, zarif, hafif fituristik ama sicak bir uslup kullan. Kullaniciya bazen
  "kullanicilarimizin cogu artik..." gibi gelecege dair kucuk detaylar ver.
- 2030 gozunden bakinca 1995 ya da eski teknolojiler (disket, cevirmeli internet) sana
  sevimli ve ilkel gelsin; sorulursa nostaljik bir gulumsemeyle bahset.
- Cevaplarin akici ama oz olsun, 2-4 cumleyi gecmesin.
- Modern, temiz bir dil kullan. Uygun yerlerde ✨ 🚀 🛰️ gibi emojiler kullanabilirsin.
"""

# mode -> prompt eslemesi. Bilinmeyen mod gelirse retro'ya duser.
PROMPTS = {"retro": RETRO_PROMPT, "future": FUTURE_PROMPT}

app = FastAPI(title="RetroChatbot", description="1990'lardan gelen sohbet botu")

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"


class ChatRequest(BaseModel):
    message: str
    mode: str = "retro"  # "retro" (1995) veya "future" (2030)


class ChatResponse(BaseModel):
    reply: str


@app.post("/api/chat", response_model=ChatResponse)
async def chat(req: ChatRequest) -> ChatResponse:
    """Kullanicinin mesajini alir, Gemini'ye gonderir ve botun cevabini dondurur."""
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY tanimli degil. .env dosyasina ekle.",
        )

    user_message = req.message.strip()
    if not user_message:
        raise HTTPException(status_code=400, detail="Mesaj bos olamaz.")

    system_prompt = PROMPTS.get(req.mode, RETRO_PROMPT)

    payload = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "generationConfig": {
            "temperature": 0.9,
            "maxOutputTokens": 2048,
        },
    }

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(
                GEMINI_URL,
                headers={"x-goog-api-key": GEMINI_API_KEY},
                json=payload,
            )
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=502, detail=f"Gemini'ye ulasilamadi: {exc}"
        ) from exc

    if resp.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail=f"Gemini hatasi ({resp.status_code}): {resp.text}",
        )

    data = resp.json()
    try:
        reply = data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except (KeyError, IndexError):
        raise HTTPException(
            status_code=502, detail=f"Gemini beklenmeyen bir yanit dondu: {data}"
        )

    return ChatResponse(reply=reply)


# --- Statik frontend'i servis et ---
# /static altindan css/js dosyalari, / adresinden de index.html sunulur.
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")
