import discord
from os import environ
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

token = environ["TOKEN"]

@client.event
async def on_ready():
    print("Logged in as a bot {0.user}".format(client))

@client.event
async def on_message(message):
    username = str(message.author).split("#")[0]
    channel = str(message.channel.name)
    user_message = str(message.content)

    print(f'Message {user_message} by {username} on {channel}')

    if message.author == client.user:
        return

    if channel == "general":
        if "//x.com" in user_message or "//twitter.com" in user_message:
            await message.channel.send(user_message.replace("x.com", "fixupx.com").replace("twitter.com", "fixupx.com"))
            return
        elif "//www.instagram.com" in user_message or "//instagram.com" in user_message:
            await message.channel.send(user_message.replace("instagram.com", "oginstagram.com"))

client.run(token)
