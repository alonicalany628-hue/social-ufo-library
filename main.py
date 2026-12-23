import os, requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👽 Welcome to Social UFO Library 👽\n\n"
        "Free Books From Another Galaxy\n\n"
        "Ketik: /cari + judul buku\n"
        "Contoh: /cari sherlock holmes"
    )

async def cari(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = " ".join(context.args)
    if not query:
        await update.message.reply_text("Judulnya mana? Contoh: /cari alice in wonderland")
        return
    await update.message.reply_text(f"👽 Nyariin '{query}' di galaksi...")
    try:
        r = requests.get(f"https://gutendex.com/books/?search={query}", timeout=10).json()
        if r['results']:
            buku = r['results'][0]
            pdf_url = buku['formats'].get('application/pdf')
            if pdf_url:
                await update.message.reply_document(document=pdf_url, caption=f"📖 {buku['title']}\n👽 Social UFO Library | Free Books From Another Galaxy")
                return
    except: pass
    try:
        r = requests.get(f"https://openlibrary.org/search.json?q={query}&limit=5", timeout=10).json()
        if r['docs']:
            for doc in r['docs']:
                ia_id = doc.get('ia', [None])[0] if doc.get('ia') else None
                if ia_id:
                    pdf_url = f"https://archive.org/download/{ia_id}/{ia_id}.pdf"
                    await update.message.reply_document(document=pdf_url, caption=f"📖 {doc.get('title')}\n👽 Social UFO Library | Free Books From Another Galaxy")
                    return
    except: pass
    await update.message.reply_text("👽 Waduh gak ketemu yang gratis di galaksi ini, coba judul Inggrisnya.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("cari", cari))
print("Social UFO Library jalan...")
app.run_polling()
