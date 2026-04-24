import discord
import random
import time

from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='#', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')
    
#bot focado em resolver poluição


@bot.command()
async def dica(ctx):
    dicas = [
        "pode utilizar uma garrafa pet como um vaso ou até como um regador automatico",
        "pneus velhos podem ser usados como uma base para mudas de arvores",
        "utilize caixas de leites vazia como porta-lapis. "
    ]
    await ctx.send(random.choice(dicas))
    
bot.command()
async def desafio(ctx):
    desafios = [
        "faça um polvinho usando um rolo de papel vazio",
        "monte um 'mini habitat' dentro de uma garrafa pet",
        "contrua um foguete de garrafa pet a base de pressão"
    ]

bot.command()
async def garrafafoguete(ctx):
    await ctx.send("https://labdemon.ufpa.br/mecanica-dos-solidos/foguete-por-pressao-i")

bot.run("")