// ~*~ RetroBot 95 / NEXUS 2030 - sohbet mantigi ~*~

const messagesEl = document.getElementById("messages");
const inputEl = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const modeToggle = document.getElementById("modeToggle");

// Her mod icin arayuz metinleri ve ayarlari
const MODES = {
    retro: {
        botName: "RetroBot",
        typing: "modem baglaniyor",
        pageTitle: "~*~ RetroBot 95 ~*~ Zaman Yolculugu Sohbet Odasi",
        marquee:
            "*** RETROBOT 95'E HOS GELDIN! *** BU SITE NETSCAPE NAVIGATOR ICIN " +
            "OPTIMIZE EDILMISTIR *** EN IYI GORUNUM 800x600 ***",
        title: "<< RetroBot 95 >>",
        subtitle: "1990'lardan sana selam gonderen sohbet botu!",
        chatTitle: '\u{1F4AC} SOHBET.EXE <span class="win-buttons">[_] [□] [X]</span>',
        counter: 'Bu siteyi <span id="visitorCount">000042</span> kisi ziyaret etti!',
        footer:
            "\u{1F6E0} Bu site yapim asamasindadir \u{1F6E0} <br>" +
            '<font size="1">Best viewed with Netscape Navigator 3.0 @ 56k modem</font><br>' +
            '<font size="1">&copy; 1995 RetroBot Web Ring - Tum haklari saklidir (galiba)</font>',
        placeholder: "Mesajini buraya yaz...",
        toggle: "⚡ MODERNLESTIR » 2030'A GEC",
        greeting:
            "Selam dostum! :) Ben RetroBot, su an 1995 yilindayiz ve modemim yeni " +
            "baglandi. Bana bir sey yaz bakalim!",
    },
    future: {
        botName: "NEXUS",
        typing: "sinaptik aglar isleniyor",
        pageTitle: "NEXUS 2030 // Neural Assistant",
        marquee:
            "✦ NEXUS 2030 NORAL AGINA BAGLANDIN ✦ KUANTUM CEKIRDEK AKTIF ✦ " +
            "HOLOGRAFIK ARAYUZ HAZIR ✦",
        title: "NEXUS 2030",
        subtitle: "2030'dan konusan yapay zeka asistanin ✨",
        chatTitle: "\u{1F6F0}️ NEXUS · Neural Interface",
        counter:
            'Su an <span id="visitorCount">000042</span> noral baglanti aktif',
        footer:
            "\u{1F680} Kuantum bulut uzerinde calisiyor · Gecikme 0.2ms <br>" +
            "&copy; 2030 NEXUS Neural Systems · Tum sinapslar senkronize",
        placeholder: "NEXUS'a bir sey sor...",
        toggle: "\u{1F4FC} GERI SAR « 1995'E DON",
        greeting:
            "Merhaba, ben NEXUS ✨ Yil 2030 ve noral agina basariyla baglandin. " +
            "Sana nasil yardimci olabilirim? \u{1F680}",
    },
};

let currentMode = "retro";

// Bir mesaj balonu ekler. type: "user" | "bot" | "error"
function addMessage(type, text) {
    const div = document.createElement("div");
    div.className = "msg " + type;
    const label =
        type === "user"
            ? "Sen"
            : type === "error"
            ? "SISTEM"
            : MODES[currentMode].botName;
    const b = document.createElement("b");
    b.textContent = label + ": ";
    div.appendChild(b);
    div.appendChild(document.createTextNode(text));
    messagesEl.appendChild(div);
    messagesEl.scrollTop = messagesEl.scrollHeight;
    return div;
}

// "yaziyor..." gecici balonu
function addTyping() {
    const cfg = MODES[currentMode];
    const div = document.createElement("div");
    div.className = "msg bot";
    div.innerHTML =
        "<b>" + cfg.botName + ":</b> <span class='typing'>" + cfg.typing + "</span>";
    messagesEl.appendChild(div);
    messagesEl.scrollTop = messagesEl.scrollHeight;
    return div;
}

// Secili moda gore tum arayuzu ve metinleri gunceller
function applyMode(mode) {
    currentMode = mode;
    const cfg = MODES[mode];

    document.body.className = mode + "-mode";
    document.title = cfg.pageTitle;
    document.getElementById("topMarquee").innerHTML = cfg.marquee;
    document.getElementById("mainTitle").textContent = cfg.title;
    document.getElementById("subtitle").textContent = cfg.subtitle;
    document.getElementById("chatTitle").innerHTML = cfg.chatTitle;
    document.getElementById("counterLabel").innerHTML = cfg.counter;
    document.getElementById("footer").innerHTML = cfg.footer;
    inputEl.placeholder = cfg.placeholder;
    modeToggle.innerHTML = cfg.toggle;

    // Sohbeti sifirla ve moda uygun karsilama mesajini goster
    messagesEl.innerHTML = "";
    addMessage("bot", cfg.greeting);
    randomizeVisitorCount();
}

function randomizeVisitorCount() {
    const el = document.getElementById("visitorCount");
    if (el) {
        const n = 42 + Math.floor(Math.random() * 900);
        el.textContent = String(n).padStart(6, "0");
    }
}

async function sendMessage() {
    const text = inputEl.value.trim();
    if (!text) return;

    addMessage("user", text);
    inputEl.value = "";
    inputEl.disabled = true;
    sendBtn.disabled = true;

    const typingEl = addTyping();

    try {
        const resp = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text, mode: currentMode }),
        });

        typingEl.remove();

        if (!resp.ok) {
            let detail = "Bir hata olustu.";
            try {
                const err = await resp.json();
                detail = err.detail || detail;
            } catch (_) {}
            addMessage("error", detail);
        } else {
            const data = await resp.json();
            addMessage("bot", data.reply);
        }
    } catch (e) {
        typingEl.remove();
        const msg =
            currentMode === "future"
                ? "Noral baglanti kesildi. Tekrar dene :("
                : "Baglanti kurulamadi. Modem kablosu takili mi? :(";
        addMessage("error", msg);
    } finally {
        inputEl.disabled = false;
        sendBtn.disabled = false;
        inputEl.focus();
    }
}

sendBtn.addEventListener("click", sendMessage);
inputEl.addEventListener("keydown", (e) => {
    if (e.key === "Enter") sendMessage();
});

modeToggle.addEventListener("click", () => {
    applyMode(currentMode === "retro" ? "future" : "retro");
    inputEl.focus();
});

window.addEventListener("load", () => {
    applyMode("retro");
});
