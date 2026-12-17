import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

class PrayBot(commands.Bot):
    async def setup_hook(self):
        await self.tree.sync()

bot: PrayBot = PrayBot(command_prefix='.', intents=discord.Intents.all())

load_dotenv()  # Reads the .env file


@bot.event # in console startup
async def on_ready():
    print(f"Logged in as {bot.user.name}")

@bot.tree.command(name='pryz', description='States who is the best') # pryz command
async def pryz(interaction: discord.Interaction):
    await interaction.response.send_message('pryz is the best')

@bot.tree.command(name='name', description='Display your username') # name command
async def name(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.user.name)

# test



bot.run(os.getenv('DISCORD_TOKEN'))