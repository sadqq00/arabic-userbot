
from pyrogram import Client, filters

app = Client("my_bot")

@app.on_message(filters.command("الاوامر", prefixes="."))
def commands(client, message):
    message.reply_text("✅ الأوامر المتاحة:\n.تشغيل - لتشغيل البوت\n.ايقاف - لإيقاف البوت\n.معلومات - لعرض معلومات الحساب")

@app.on_message(filters.command("تشغيل", prefixes="."))
def start_bot(client, message):
    message.reply_text("✅ تم تشغيل البوت.")

@app.on_message(filters.command("ايقاف", prefixes="."))
def stop_bot(client, message):
    message.reply_text("🛑 تم إيقاف البوت.")

@app.on_message(filters.command("معلومات", prefixes="."))
def info(client, message):
    user = message.from_user
    info = f"👤 الاسم: {user.first_name}\n🆔 المعرف: {user.id}"
    message.reply_text(info)

app.run()
