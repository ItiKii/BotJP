import discord
from discord.ext import commands
from discord import app_commands
import json
import os
import asyncio

# Configuração
TOKEN = "coloque seu token aqui" 

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

class KanaBot(commands.Bot):
    """Classe principal do bot"""
    
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)
        self.fixed_channel_id = None
        self.user_stats = {}
        self.user_xp = {}
        self.active_trainings = {}
        self.treino_manager = None
        self.load_data()

    async def setup_hook(self):
        """Configuração inicial do bot"""
        # Importa e configura comandos
        from comandos import setup_comandos
        setup_comandos(self)
        
        # Sincroniza comandos
        try:
            synced = await self.tree.sync()
            print(f"✅ {len(synced)} comandos sincronizados!")
        except Exception as e:
            print(f"❌ Erro ao sincronizar comandos: {e}")

    def load_data(self):
        """Carrega dados dos usuários"""
        if os.path.exists('user_stats.json'):
            with open('user_stats.json', 'r') as f:
                self.user_stats = json.load(f)
        if os.path.exists('user_xp.json'):
            with open('user_xp.json', 'r') as f:
                self.user_xp = json.load(f)

    def save_data(self):
        """Salva dados dos usuários"""
        with open('user_stats.json', 'w') as f:
            json.dump(self.user_stats, f)
        with open('user_xp.json', 'w') as f:
            json.dump(self.user_xp, f)

# Instancia o bot
bot = KanaBot()

# ==========================
# EVENTOS
# ==========================

@bot.event
async def on_ready():
    """Quando o bot está pronto"""
    print(f"✅ Bot conectado como {bot.user}")
    
    # Inicializa TreinoManager
    from treino_manager import TreinoManager
    bot.treino_manager = TreinoManager(bot)
    
    # Lista comandos
    commands = await bot.tree.fetch_commands()
    print(f"📋 Comandos registrados: {[cmd.name for cmd in commands]}")
    
    # Status personalizado
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.listening, 
            name="/ajuda | 日本語"
        )
    )

@bot.event
async def on_message(message):
    """Processa mensagens"""
    if message.author.bot:
        return
    
    # Verifica treino ativo
    if message.author.id in bot.active_trainings:
        training = bot.active_trainings[message.author.id]
        if training.get("current_user") == message.author.id:
            await bot.treino_manager.handle_response(message)
            return
    
    await bot.process_commands(message)

# ==========================
# INICIALIZAÇÃO
# ==========================

if __name__ == "__main__":
    try:
        bot.run(TOKEN)
    except discord.errors.PrivilegedIntentsRequired:
        print("❌ Erro: Ative as intents no portal do Discord!")
        print("1. Acesse: https://discord.com/developers/applications")
        print("2. Selecione seu bot")
        print("3. Vá em 'Bot' > 'Privileged Gateway Intents'")
        print("4. Ative: PRESENCE INTENT, SERVER MEMBERS INTENT e MESSAGE CONTENT INTENT")
    except Exception as e:
        print(f"❌ Erro ao iniciar o bot: {e}")