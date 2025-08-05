import discord
from discord.ext import commands
import requests
import os

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
NUMLOOKUP_API_KEY = os.getenv("NUMLOOKUP_API_KEY")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot ist online als {bot.user}")

@bot.command()
async def nummer(ctx, telefonnummer: str):
    await ctx.send(f"🔍 Suche Infos zu `{telefonnummer}` …")

    headers = {"Authorization": f"Bearer {NUMLOOKUP_API_KEY}"}
    url = f"https://api.numlookupapi.com/v1/lookup?number={telefonnummer}"

    try:
        response = requests.get(url, headers=headers)
        data = response.json()

        if not data.get("valid"):
            await ctx.send("❌ Ungültige oder nicht gefundene Nummer.")
            return

        antwort = (
            f"📞 **Name:** {data.get('name', '–')}\n"
            f"🌍 **Land:** {data.get('country_name', '–')}\n"
            f"🏙️ **Ort:** {data.get('location', '–')}\n"
            f"📡 **Anbieter:** {data.get('carrier', '–')}\n"
            f"🔢 **Typ:** {data.get('line_type', '–')}"
        )

        await ctx.send(antwort)

    except Exception as e:
        await ctx.send("⚠️ Fehler bei der Anfrage.")
        print(e)

bot.run(DISCORD_TOKEN)
