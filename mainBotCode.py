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
    senderUsername = str(message.author).split("#")[0]
    channel = str(message.channel.name)
    user_message = str(message.content)

    print(f'Message {user_message} by {senderUsername} on {channel}')

    if message.author == client.user:
        return


    if channel == "general":
        #attempt to reuse existing webhook to avoid hitting channel limits
        webhooks = await message.channel.webhooks()
        webhook = discord.utils.get(webhooks, name="ImpersonatorHook")

        #create new webhook if none have been created
        if webhook is None:
            webhook = await message.channel.create_webhook(name="ImpersonatorHook")

        if "//x.com" in user_message or "//twitter.com" in user_message:
            await message.delete()
            fixlink = user_message.replace("x.com", "fixupx.com").replace("twitter.com", "fixupx.com")
            linkAndTracker = fixlink.partition("?")[2].split(maxsplit=1)
            if len(linkAndTracker) == 0:
                tracker = ""
            else :
                tracker = fixlink.partition("?")[2].split(maxsplit=1)[0]
            if tracker == "":
                await webhook.send(
                    content=fixlink,
                    username=senderUsername,
                    avatar_url=message.author.display_avatar.url
                )
            else:
                await webhook.send(
                    content=fixlink.partition(tracker)[0] + " " + fixlink.partition(tracker)[2],
                    username=senderUsername,
                    avatar_url=message.author.display_avatar.url
                )
            return
        elif "//www.instagram.com" in user_message or "//instagram.com" in user_message:
            await message.delete()
            fixlink = user_message.replace("instagram.com", "oginstagram.com")
            linkAndTracker = fixlink.partition("?")[2].split(maxsplit=1)
            if len(linkAndTracker) == 0:
                tracker = ""
            else:
                tracker = fixlink.partition("?")[2].split(maxsplit=1)[0]
            if tracker == "":
                await webhook.send(
                    content=fixlink,
                    username=senderUsername,
                    avatar_url=message.author.display_avatar.url
                )
            else:
                await webhook.send(
                    content=fixlink.partition(tracker)[0] + " " + fixlink.partition(tracker)[2],
                    username=senderUsername,
                    avatar_url=message.author.display_avatar.url
                )

client.run(token)
