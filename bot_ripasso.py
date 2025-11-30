import discord
from discord.ext import commands
"""
Per proteggere il vostro token da github, potete creare un file .env(chiamatelo proprio così) per salvare quelle che vengono chiamate variabili d'ambiente.
Importiamo la libreria os, che interagisce col nostro sistema operativo e può quindi estrarre le variabili che mettiamo nel file .env
"""
import os

# os.getcwd() per prendere la directory dove sta venendo eseguito il file
# qui nella variabile token ci salviamo il valore di os.getenv, che restutisce il valore della variabile d'ambiente inserita tra parantesi
token = os.getenv('DISCORD_BOT_TOKEN')


# salviamo nella variabile intents ci salviamo la classe Intents, che sarebbero i permessi del bot
# faremo le classi in futuro, ma se siete curiosi avete una lunga lettura da fare: https://www.programmareinpython.it/video-corso-python-programmazione-a-oggetti/01-classi-e-istanze/
intents = discord.Intents.default()
intents.message_content = True # permesso di leggere i messaggi

# creaimo il bot "instanziando" la classe Bot(sottoclasse di Client) a cui dobbiamo passare i parametri command_prefix e intents, rispettivamente il prefisso per i comandi e i permessi
bot = commands.Bot(command_prefix='/', intents=intents)

"""
Il decoratore event registra un evento a cui il bot deve reagire. Gli associamo una funzione da eseguire quando si verifica quell'evento.
Il nome della funzione deve essere specifico per l'evento. La funzione deve essere asincrona(async).
L'evento on_ready si verifica quando il bot si avvia correttamente, che purtroppo non vuol dire che funzionerà tutto :^)
"""
@bot.event
async def on_ready():
    print(f'{bot.user.name} si è collegato, per ora funziona(non durerà molto)')

"""
Per creare un comando usiamo il decoratore bot.command, associandogli sempre una funzione il cui nome viene scelto da noi e che corrisponderà al nome del comando.
Un comando deve sempre avere il parametro ctx, ovvero il contesto del messaggio. 

Context(ctx) ci dà tutte le informazioni che ci servono per sapere come il comando è stato eseguito:
- ctx.message restituisce il messaggio del comando
- ctx.author restituisce l'autore che ha chiamato il comando
- ctx.send() manda un messaggio nel canale in cui è stato chiamato il comando

Tutti i parametri posizionali che mettiamo alla funzione sono informazioni che l'utente ci passerà quando chiama il comando. Ciascuna parola corrisponde a un parametro.
"""
@bot.command()
async def test(ctx, arg):
    await ctx.send(f"pappagalli be like: {arg}")

# con with open() leggiamo il file e lo convertiamo in un oggetto File usando discord.File, in modo che discord possa leggerlo e mandarlo
@bot.command()
async def ping(ctx):
    with open("discord/img.jpg", "rb") as f:
        picture = discord.File(f)
        await ctx.send(file=picture)

# mi rifiuto di spiegarlo questo
bot.run(token)