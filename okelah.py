import asyncio
from neonize import Client, Event, EventType

MY_PHONE = "62812345678"
MY_COUNTRY = "62"
MAX_REPORTS = 100

async def spamreporttarget(client, targetnumber, sendernumber):
    attempts = 0

    # Loop langsung melakukan report tanpa cek dummy
    while attempts < MAX_REPORTS:
        try:
            await client.reportspam(targetnumber, reason="Spam, Scam, Junk")
            attempts += 1
        except Exception:
            attempts += 1
        
        # Delay kecil agar tidak terlalu cepat terkendala rate limit server
        await asyncio.sleep(0.5)

    # Kirim notifikasi selesai (target dianggap berhasil di-spam atau limit tercapai)
    msg = f"Maksimum {MAX_REPORTS} laporan dikirim ke {targetnumber}."
    await client.sendmessage(sendernumber, msg)

async def main():
    client = Client(myphone=MY_PHONE, mycountry=MY_COUNTRY, servermode=True, forcelogin=True)

    @client.on(EventType.MESSAGE)
    async def on_message(event):
        sender = event.sender
        text = event.text.lower()
        if text.startswith(".band"):
            parts = text.split()
            if len(parts) < 2:
                await client.sendmessage(sender, "Format: .band [nomortarget]")
                return
            
            await client.sendmessage(sender, f"Bot mulai membanjiri {parts[1]}...")
            asyncio.create_task(spamreporttarget(client, parts[1], sender))

    async with client:
        await client.connect()
        print("Bot Online. Menunggu perintah .band [nomor]...")
        await client.idle()

if __name__ == "__main__":
    asyncio.run(main())
