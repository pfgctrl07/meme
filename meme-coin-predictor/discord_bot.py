import discord
from model import predict_coin
from data.coingecko import get_trending_coins

TOKEN = "MTQ4NTU3ODQ4NzAzMjA1Nzk5Nw.GxAJAS.HHa5BIhQweoD3NZ3th1IUtXTYO4SCjhi_TjM70"

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"🤖 Bot is online as {client.user}")


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    msg = message.content.lower()

    # 🔮 Predict command
    if msg.startswith("!predict"):
        await message.channel.send("🔍 Analyzing...")

        try:
            coin = msg.split(" ")[1]
        except:
            await message.channel.send("❗ Use: !predict <coin>")
            return

        result = predict_coin(coin)
        await message.channel.send(result)

    # 🔥 Trending command
    elif msg.startswith("!top"):
        coins = get_trending_coins()

        if coins:
            response = "🔥 Trending Coins:\n\n"
            for c in coins[:5]:
                response += f"• {c}\n"

            await message.channel.send(response)
        else:
            await message.channel.send("⚠️ Could not fetch trending coins")


client.run(TOKEN)