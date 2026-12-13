import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

bot: commands.Bot = commands.Bot(command_prefix='.', intents=discord.Intents.all())

load_dotenv()  # Reads the .env file

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")

@bot.command()
async def pryz(ctx: commands.Context):
    await ctx.send('Pryz is the best')

@bot.command()
async def name(ctx: commands.Context):
    await ctx.send(f'{ctx.author.name} is the best')

bot.run(os.getenv('DISCORD_TOKEN'))