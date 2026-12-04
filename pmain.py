
import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"PSYCHO CORE is online: {bot.user}")

@bot.event
async def on_member_join(member):
    channel = member.guild.system_channel
    if channel:
        await channel.send(
            f"Welcome {member.mention} to **{member.guild.name}**!"
        )

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}! PSYCHO CORE is online.")

@bot.command()
async def help(ctx):
    await ctx.send(
        "**PSYCHO CORE Commands**\n"
        "`!hello` - Check if bot is online\n"
        "`!help` - Show commands"
    )

TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is not set!")

bot.run(TOKEN)
