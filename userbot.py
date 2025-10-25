import logging
import asyncio
import os
from pyrogram import Client, filters, idle
from pyrogram.types import Message

# Hata ayıklama loglarını görmek istersen bu satırları aktif bırakabilirsin.
# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')


# --- BURAYI DÜZENLE ---
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
BENIM_USER_ID = int(os.getenv("BENIM_USER_ID"))

# === DEĞİŞİKLİK 1: Kanalları bir liste olarak tanımla ===
# Dinlemek istediğin tüm kanalların kullanıcı adlarını veya ID'lerini buraya ekle.
# Kullanıcı adları tırnak içinde ("kanaladi"), ID'ler ise normal sayı olarak (-100...) yazılır.
IZLENECEK_KANALLAR = [
    "bayanaktuel",
    "firsatz",
    "onual_firsat",
]

ANAHTAR_KELIMELER = ["telefon", "sweatshirt", "ayakkabı"]
# --------------------


app = Client("my_account", api_id=API_ID, api_hash=API_HASH)
bot = Client("my_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)


# === DEĞİŞİKLİK 2: Filtreyi güncelleyerek listeyi kullan ===
@app.on_message(filters.chat(IZLENECEK_KANALLAR) & filters.text)
async def mesaj_takip(client: Client, message: Message):
    """
    Bu fonksiyon, izlenen kanallar listesindeki her yeni metin mesajını yakalar.
    """
    gelen_mesaj = message.text
    
    # === DEĞİŞİKLİK 3: Bildirim mesajına kanal adını ekle ===
    # message.chat.title, mesajın geldiği kanalın adını bize verir.
    kanal_adi = message.chat.title 
    print(f"'{kanal_adi}' kanalından gelen mesaj: '{gelen_mesaj[:50]}...'")

    mesaj_kucuk_harf = gelen_mesaj.lower()

    for kelime in ANAHTAR_KELIMELER:
        if kelime in mesaj_kucuk_harf:
            print(f"'{kelime}' kelimesi '{kanal_adi}' kanalında bulundu! Bildirim gönderiliyor...")

            # Bildirim metnini daha bilgilendirici hale getiriyoruz.
            bildirim_metni = (
                f"🔔 **Uyarı!**\n\n"
                f"**Kanal:** `{kanal_adi}`\n"
                f"**Bulunan Kelime:** `{kelime}`\n\n"
                f"Mesajın kendisine gitmek için [tıklayın]({message.link}).\n\n"
                f"--- *Orijinal Mesaj* ---\n"
                f"{gelen_mesaj}"
            )
            
            await bot.send_message(
                chat_id=BENIM_USER_ID,
                text=bildirim_metni,
                parse_mode="markdown",
                disable_web_page_preview=True
            )
            break

async def main():
    """Ana fonksiyon, hem kullanıcı hem de bot istemcisini başlatır."""
    print("İstemciler başlatılıyor...")
    await app.start()
    await bot.start()
    print("İstemciler başarıyla başlatıldı.")
    
    # Başlangıç mesajını güncelliyoruz.
    print(f"Toplam {len(IZLENECEK_KANALLAR)} kanal dinleniyor: {IZLENECEK_KANALLAR}")
    
    await idle()
    print("İstemciler durduruluyor...")
    await app.stop()
    await bot.stop()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Program sonlandırıldı.")
