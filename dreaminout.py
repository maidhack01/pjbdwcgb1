import os
import discord
from discord.ext import commands, tasks
from flask import Flask
import threading
import itertools

# ---------------- Discord Bot ----------------
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ---------------- ID ห้อง ----------------
WELCOME_CHANNEL_ID = 1418286357448753343  # ใส่ ID ห้อง welcome
GOODBYE_CHANNEL_ID = 1418527375360004159  # ใส่ ID ห้อง goodbye

# ---------------- Status List ----------------
statuses = itertools.cycle([
    {"type": discord.ActivityType.playing, "name": "โลกแห่งความฝัน 🌙"},
    {"type": discord.ActivityType.watching, "name": "สมาชิกในโลกแห่งฝัน 🌌"},
    {"type": discord.ActivityType.listening, "name": "เสียงเพลงจากดรีม 🌠"}
])

# ---------------- Event : ผู้เล่นเข้า ----------------
@bot.event
async def on_member_join(member):
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if not channel:
        return

    embed = discord.Embed(
        title="🌌 ยินดีต้อนรับสู่โลกแห่งความฝัน ✨",
        description=f"สวัสดี {member.mention} ยินดีต้อนรับเข้าสู่ **{member.guild.name}**\n\n"
                    f"🌙 ขอให้คุณพบเจอมิตรภาพ ความสนุก และแรงบันดาลใจในที่แห่งนี้ 💫",
        color=discord.Color.from_rgb(180, 160, 255)
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_image(url="https://cdn.discordapp.com/attachments/1418349035508465684/1418589376086282361/lv_0_20250919202712.gif?ex=68ceabcf&is=68cd5a4f&hm=2f497f24b41980ce6935e22f3032922ac98a9a8db180cb42898982fc524bff8f")
    embed.set_footer(text="✨ Dream Realm • โลกแห่งความฝัน")

    await channel.send(embed=embed)

# ---------------- Event : ผู้เล่นออก ----------------
@bot.event
async def on_member_remove(member):
    channel = bot.get_channel(GOODBYE_CHANNEL_ID)
    if not channel:
        return

    embed = discord.Embed(
        title="🌠 ลาก่อน...ผู้เดินทางในโลกแห่งฝัน",
        description=f"{member.mention} ได้ออกจาก **{member.guild.name}** ไปแล้ว...\n\n"
                    f"☁️ ขอให้เส้นทางของคุณเต็มไปด้วยความสุขและฝันดี 🌙",
        color=discord.Color.from_rgb(150, 200, 255)
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_image(url="https://media.giphy.com/media/l3vR85PnGsBwu1PFK/giphy.gif")
    embed.set_footer(text="🌌 Dream Realm • โลกแห่งความฝัน")

    await channel.send(embed=embed)

# ---------------- On Ready ----------------
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    change_status.start()  # เริ่ม Task เปลี่ยนสถานะ

# ---------------- Task เปลี่ยนสถานะ ----------------
@tasks.loop(seconds=60)
async def change_status():
    status = next(statuses)
    activity = discord.Activity(type=status["type"], name=status["name"])
    await bot.change_presence(status=discord.Status.idle, activity=activity)

# ---------------- Flask Healthcheck ----------------
app = Flask("")

@app.route("/")
def home():
    return "Bot is running! ✅"

def run_flask():
    app.run(host="0.0.0.0", port=5000)

# ---------------- Run Flask + Bot ----------------
if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    TOKEN = os.getenv("DISCORD_TOKEN")
    bot.run(TOKEN)
