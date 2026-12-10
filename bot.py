from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import requests, socket
import os

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo Rajun! Bot v3 udah hidup!\n\n/cek google.com\n/ip google.com\n/cuaca Takengon\n/tanya apa aja")

async def cek(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Cara pake: /cek google.com")
        return
    web = context.args[0]
    if "http" not in web:
        web = "https://" + web
    await update.message.reply_text(f"Lagi ngecek {web}...")
    try:
        r = requests.get(web, timeout=5)
        await update.message.reply_text(f"✅ {web} HIDUP! Status: {r.status_code}")
    except:
        await update.message.reply_text(f"❌ {web} GAGAL!")

async def ipcek(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Cara pake: /ip google.com")
        return
    domain = context.args[0].replace("https://","").replace("http://","").split("/")[0]
    try:
        ip = socket.gethostbyname(domain)
        info = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()
        await update.message.reply_text(f"🌐 Domain: {domain}\n📍 IP: {ip}\n🏳️ Negara: {info.get('country')}\n🏙️ Kota: {info.get('city')}\n🏢 Provider: {info.get('isp')}")
    except:
        await update.message.reply_text("Gagal!")

async def cuaca(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kota = " ".join(context.args) if context.args else "Takengon"
    try:
        data = requests.get(f"https://wttr.in/{kota}?format=j1", timeout=5).json()
        cur = data['current_condition'][0]
        await update.message.reply_text(f"🌦️ Cuaca {kota}:\n🌡️ Suhu: {cur['temp_C']}°C\n☁️ Cuaca: {cur['weatherDesc'][0]['value']}\n💧 Kelembaban: {cur['humidity']}%")
    except:
        await update.message.reply_text("Gagal cek cuaca!")

async def tanya(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Cara pake: /tanya siapa kamu?")
        return
    pertanyaan = " ".join(context.args)
    await update.message.reply_text("🧠 Lagi mikir...")
    try:
        url = f"https://text.pollinations.ai/{pertanyaan}"
        r = requests.get(url, timeout=30)
        await update.message.reply_text(r.text[:3000])
    except:
        await update.message.reply_text("Otak gue lagi error!")

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "halo" in text or "hai" in text or text == "p":
        await update.message.reply_text("Halo juga Rajun!")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("cek", cek))
app.add_handler(CommandHandler("ip", ipcek))
app.add_handler(CommandHandler("cuaca", cuaca))
app.add_handler(CommandHandler("tanya", tanya))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
print("Bot v3 jalan...")
app.run_polling()
