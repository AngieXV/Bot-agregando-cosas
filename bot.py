import discord
import random

# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send("hi!")

    elif message.content.startswith("$how are you"):
        await message.channel.send("fine thank you")

    elif message.content.startswith('$bye'):
        await message.channel.send("55255966")

    elif message.content.startswith('$ping'):
        await message.channel.send("pong")
    
    elif message.content.startswith('$con'):
        await message.channel.send(f'Bot koodland.')
    
    elif message.content.startswith('$tienes sentimientos'):
        await message.channel.send(f'No tengo sentimientos, soy un bot.')
    
    elif message.content.startswith('$moneda'):
        resultado = random.choice([" Cara", " Cruz"])
        await message.channel.send(resultado)

    elif message.content.startswith('$dado'):
        resultado = random.randint(1, 6)

   
    elif message.content.startswith('$emoji'):
        emojis = ["😀", "😂", "🥶", "😎", "🤖", "🔥", "🎉", "🐍"]
        await message.channel.send(random.choice(emojis))


client.run("MTQ2MzYyODI5NTgxMDg0Njg2Mg.GA6US4.mDHyxI_SnqNo8ex4F3_Xoj78nFtRERdFNIgJlM")