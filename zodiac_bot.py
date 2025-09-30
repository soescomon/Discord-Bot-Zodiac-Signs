import discord
import os
from dotenv import load_dotenv
from discord.ext import commands
from Aquarius import Aquarius
from Aries import Aries
from Cancer import Cancer
from Capricorn import Capricorn
from Gemini import Gemini
from Leo import Leo
from Libra import Libra
from Pisces import Pisces
from Sagittarius import Sagittarius
from Scorpio import Scorpio
from Taurus import Taurus
from Virgo import Virgo

all_zodiacs= {'Aquarius' : Aquarius(),
              'Aries': Aries(),
              'Cancer': Cancer(),
              'Capricorn': Capricorn(),
              'Gemini': Gemini(),
              'Leo': Leo(),
              'Libra':Libra(),
              'Pisces':Pisces(),
              'Sagittarius': Sagittarius(),
              'Scorpio': Scorpio(),
              'Taurus': Taurus(),
              'Virgo': Virgo()
              }
load_dotenv()
TOKEN=os.getenv('DISCORD_TOKEN')

intents=discord.Intents.all()
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.command()
async def zodiac(ctx,zodiacal):
    sign=all_zodiacs.get(zodiacal)
    if sign:
        await ctx.send(str(sign))
    else:
        await ctx.send('Please try again')

bot.run(TOKEN)