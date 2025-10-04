
import discord
from discord.ext import commands
from config import token
import speech_recognition as speech_recog

intents = discord.Intents.default()
intents.message_content = True

client = commands.Bot(command_prefix=',', intents=intents)

@client.event
async def on_ready():
    print(f'Kita telah login sebagai {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith(client.command_prefix):
        await client.process_commands(message)
    else:
        await message.channel.send(message.content)

@client.command()
async def halo(ctx):
    await ctx.send('panggil gw cihuyy')
    with open('OIP.jpg', 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)

@client.command()
async def info(ctx):
    await ctx.send('tugasku membuat pesan balik atau echo')

@client.command()
async def add(ctx, left: float, right: float):
    """Adds two numbers together."""
    await ctx.send(left + right)
# subtraction two numbers
@client.command()
async def min(ctx, left: float, right: float):
    """Subtraction."""
    await ctx.send(left - right)
# multiplying two numbers
@client.command()
async def times(ctx, left: float, right: float):
    """Multiply two numbers together."""
    await ctx.send(left * right)
# division two numbers
@client.command()
async def division(ctx, left: float, right: float):
    """division."""
    await ctx.send(left / right)
# exponentioation 
@client.command()
async def exponent(ctx, left: float, right: float):
    """exponent."""
    await ctx.send(left ** right)

LANGUAGES = {
    '1': {'code': 'id', 'name': 'Indonesian'},
    '2': {'code': 'en-GB', 'name': 'English'},
    '3': {'code': 'ja', 'name': 'Japanese'},
    '4': {'code': 'ko', 'name': 'Korean'},
    '5': {'code': 'zh-CN', 'name': 'Chinese (Simplified)'}
}

@client.command()
async def speech(ctx):
    def format_langs():
        return '\n'.join([f"{key}. {value['name']}" for key, value in LANGUAGES.items()])
    
    await ctx.send("Please select a language by typing the number:\n" + format_langs())

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        user_msg = await client.wait_for('message', timeout=30.0, check=check)
        choice = user_msg.content.strip()
        
        if choice not in LANGUAGES:
            await ctx.send("Invalid language choice.")
            return
        
        selected_lang = LANGUAGES[choice]
        await ctx.send(f"Listening using local microphone. Please speak in {selected_lang['name']}...")

        mic = speech_recog.Microphone()
        recog = speech_recog.Recognizer()

        with mic as audio_file:
            recog.adjust_for_ambient_noise(audio_file)
            audio = recog.listen(audio_file)

        await ctx.send("Converting speech to text...")
        text = recog.recognize_google(audio, language=selected_lang['code'])
        await ctx.send(f"You said: `{text}`")

    except speech_recog.UnknownValueError:
        await ctx.send("Sorry, could not understand the audio.")
    except speech_recog.RequestError as e:
        await ctx.send(f"API error: {e}")
    except Exception as e:
        await ctx.send(f"Error occurred: {e}")

client.run(token)
