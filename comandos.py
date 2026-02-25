# comandos.py
"""
Módulo com todos os comandos slash do bot
"""

import discord
from discord import app_commands
import random
import asyncio

from dicionarios import KANA_DICT, DICIONARIO_DICT, NOMES_CATEGORIA
from utils import (
    create_kana_embed, create_vocabulario_embed, create_stats_embed,
    create_rank_embed, create_ajuda_embed, create_sobre_embed,
    create_hiragana_tabela_embed
)

# ==========================
# DEFINIÇÕES PARA COMANDOS
# ==========================
CATEGORIAS_VOCABULARIO = [
    app_commands.Choice(name="🔢 Números 1-10", value="numeros_1_10"),
    app_commands.Choice(name="🌈 Cores", value="cores"),
    app_commands.Choice(name="📝 Palavras Básicas", value="palavras_basicas"),
    app_commands.Choice(name="👋 Saudações", value="saudacoes"),
    app_commands.Choice(name="👨‍👩‍👧 Família", value="familia"),
    app_commands.Choice(name="📅 Dias da Semana", value="dias_semana")
]

CATEGORIAS_KANA = [
    app_commands.Choice(name="🌸 Hiragana Completo", value="hiragana_all"),
    app_commands.Choice(name="🌸 Hiragana Básico", value="hiragana_basic"),
    app_commands.Choice(name="🌸 Hiragana com Dakuten", value="hiragana_dakuten"),
    app_commands.Choice(name="🌸 Hiragana Combinado", value="hiragana_combined"),
    app_commands.Choice(name="🗾 Katakana Completo", value="katakana_all"),
    app_commands.Choice(name="🗾 Katakana Básico", value="katakana_basic"),
    app_commands.Choice(name="🗾 Katakana com Dakuten", value="katakana_dakuten"),
    app_commands.Choice(name="🗾 Katakana Combinado", value="katakana_combined"),
]

TIPOS_ESCRITA = [
    app_commands.Choice(name="🇯🇵 Romaji", value="romaji"),
    app_commands.Choice(name="🌸 Hiragana", value="hiragana"),
    app_commands.Choice(name="🗾 Katakana", value="katakana")
]

# ==========================
# FUNÇÃO DE CONFIGURAÇÃO DOS COMANDOS
# ==========================
def setup_comandos(bot):
    """Configura todos os comandos do bot"""
    
    # ==========================
    # COMANDO: /vocabulario
    # ==========================
    @bot.tree.command(name="vocabulario", description="Treine vocabulário em japonês!")
    @app_commands.describe(
        categoria="Escolha a categoria para treinar",
        tipo="Escolha como quer ver as palavras",
        quantidade="Quantidade de palavras (1-15)"
    )
    @app_commands.choices(categoria=CATEGORIAS_VOCABULARIO, tipo=TIPOS_ESCRITA)
    async def vocabulario(interaction: discord.Interaction, 
                          categoria: app_commands.Choice[str], 
                          tipo: app_commands.Choice[str],
                          quantidade: app_commands.Range[int, 1, 15] = 5):
        
        if interaction.user.id in bot.active_trainings:
            await interaction.response.send_message(
                "❌ Você já tem um treino ativo! Use `/cancelar` para terminar.", 
                ephemeral=True
            )
            return
        
        categoria_dict = DICIONARIO_DICT[categoria.value]
        palavras = random.sample(list(categoria_dict.items()), 
                                min(quantidade, len(categoria_dict)))
        
        perguntas = [(p, d, tipo.value) for p, d in palavras]
        
        from treino_manager import TreinoManager
        tm = TreinoManager(bot)
        tm.iniciar_treino(interaction.user.id, perguntas)
        
        await interaction.response.send_message(
            f"🎯 Treino de {categoria.name} iniciado! "
            f"{quantidade} palavras em {tipo.name}. Prepare-se..."
        )
        await asyncio.sleep(1)
        await tm._proxima_pergunta(interaction.user.id, interaction.channel)
    
    # ==========================
    # COMANDO: /treinar_kana
    # ==========================
    @bot.tree.command(name="treinar_kana", description="Inicia um treino de kana")
    @app_commands.describe(
        tipo="Tipo de kana para treinar",
        quantidade="Quantidade de questões (1-20)"
    )
    @app_commands.choices(tipo=CATEGORIAS_KANA)
    async def treinar_kana(interaction: discord.Interaction, 
                           tipo: app_commands.Choice[str], 
                           quantidade: app_commands.Range[int, 1, 20] = 10):
        
        if interaction.user.id in bot.active_trainings:
            await interaction.response.send_message(
                "❌ Você já tem um treino ativo! Use `/cancelar` para terminar.", 
                ephemeral=True
            )
            return
        
        kana_dict = KANA_DICT[tipo.value]
        perguntas = random.sample(list(kana_dict.items()), 
                                 min(quantidade, len(kana_dict)))
        
        from treino_manager import TreinoManager
        tm = TreinoManager(bot)
        tm.iniciar_treino(interaction.user.id, perguntas)
        
        await interaction.response.send_message(
            f"🎯 Treino de {tipo.name} iniciado! {quantidade} questões. Prepare-se..."
        )
        await asyncio.sleep(1)
        await tm._proxima_pergunta(interaction.user.id, interaction.channel)
    
    # ==========================
    # COMANDO: /buscar_palavra
    # ==========================
    @bot.tree.command(name="buscar_palavra", description="Busca uma palavra em japonês")
    @app_commands.describe(
        palavra="Palavra em português para buscar",
        tipo="Formato da resposta"
    )
    @app_commands.choices(tipo=TIPOS_ESCRITA)
    async def buscar_palavra(interaction: discord.Interaction, 
                             palavra: str,
                             tipo: app_commands.Choice[str]):
        
        palavra = palavra.lower().strip()
        encontrada = False
        
        for cat_nome, cat_dict in DICIONARIO_DICT.items():
            if palavra in cat_dict:
                dados = cat_dict[palavra]
                embed = create_vocabulario_embed(
                    palavra, dados, tipo.value, NOMES_CATEGORIA[cat_nome]
                )
                await interaction.response.send_message(embed=embed)
                encontrada = True
                break
        
        if not encontrada:
            # Busca aproximada
            sugestoes = []
            for cat_dict in DICIONARIO_DICT.values():
                for p in cat_dict.keys():
                    if palavra in p or p in palavra:
                        sugestoes.append(p)
            
            if sugestoes:
                sugs = ", ".join(sugestoes[:5])
                await interaction.response.send_message(
                    f"❌ Palavra não encontrada! Talvez você quis dizer: {sugs}",
                    ephemeral=True
                )
            else:
                await interaction.response.send_message(
                    "❌ Palavra não encontrada no dicionário!", 
                    ephemeral=True
                )
    
    # ==========================
    # COMANDO: /treinar_personalizado
    # ==========================
    @bot.tree.command(name="treinar_personalizado", 
                     description="Treina caracteres específicos por números")
    @app_commands.describe(
        tipo="Tipo de kana",
        numeros="Números separados por vírgula (ex: 1,2,3,4,5)"
    )
    @app_commands.choices(tipo=CATEGORIAS_KANA)
    async def treinar_personalizado(interaction: discord.Interaction, 
                                   tipo: app_commands.Choice[str], 
                                   numeros: str):
        
        if interaction.user.id in bot.active_trainings:
            await interaction.response.send_message(
                "❌ Você já tem um treino ativo! Use `/cancelar` para terminar.", 
                ephemeral=True
            )
            return
        
        kana_dict = KANA_DICT[tipo.value]
        lista = list(kana_dict.items())
        
        try:
            indices = [int(n.strip()) - 1 for n in numeros.split(",") if n.strip().isdigit()]
            perguntas = [lista[i] for i in indices if 0 <= i < len(lista)]
            
            if not perguntas:
                await interaction.response.send_message(
                    f"❌ Números inválidos! Use números de 1 até {len(lista)}", 
                    ephemeral=True
                )
                return
                
        except ValueError:
            await interaction.response.send_message(
                "❌ Formato inválido! Use números separados por vírgula (ex: 1,2,3,4,5)", 
                ephemeral=True
            )
            return
        
        from treino_manager import TreinoManager
        tm = TreinoManager(bot)
        tm.iniciar_treino(interaction.user.id, perguntas)
        
        await interaction.response.send_message(
            f"🎯 Treino personalizado iniciado! {len(perguntas)} questões. Prepare-se..."
        )
        await asyncio.sleep(1)
        await tm._proxima_pergunta(interaction.user.id, interaction.channel)
    
    # ==========================
    # COMANDO: /mostrar
    # ==========================
    @bot.tree.command(name="mostrar", description="Mostra lista completa de hiragana ou katakana")
    @app_commands.describe(tipo="Escolha o tipo de caractere")
    @app_commands.choices(tipo=CATEGORIAS_KANA)
    async def mostrar(interaction: discord.Interaction, tipo: app_commands.Choice[str]):
        kana_dict = KANA_DICT[tipo.value]
        await interaction.response.defer()
        embed = create_kana_embed(tipo.name, kana_dict)
        await interaction.followup.send(embed=embed)
    
    # ==========================
    # COMANDO: /hiraganas_iniciante
    # ==========================
    @bot.tree.command(name="hiraganas_iniciante", 
                     description="Mostra tabela de hiraganas para iniciantes")
    async def hiraganas_iniciante(interaction: discord.Interaction):
        embed = create_hiragana_tabela_embed()
        await interaction.response.send_message(embed=embed)
    
    # ==========================
    # COMANDO: /stats
    # ==========================
    @bot.tree.command(name="stats", description="Mostra suas estatísticas de treino")
    async def stats(interaction: discord.Interaction):
        user_id = str(interaction.user.id)
        stats = bot.user_stats.get(user_id, {"acertos": 0, "erros": 0})
        xp_data = bot.user_xp.get(user_id, {"xp": 0, "level": 1})
        
        embed = create_stats_embed(interaction.user, stats, xp_data)
        await interaction.response.send_message(embed=embed)
    
    # ==========================
    # COMANDO: /rank
    # ==========================
    @bot.tree.command(name="rank", description="Mostra o ranking de usuários")
    async def rank(interaction: discord.Interaction):
        if not bot.user_xp:
            await interaction.response.send_message(
                "📊 Ainda não há dados de ranking!", 
                ephemeral=True
            )
            return
        
        # Prepara dados para ranking
        ranking = []
        for uid, data in bot.user_xp.items():
            try:
                user = await bot.fetch_user(int(uid))
                nome = user.name
            except:
                nome = f"Usuário {uid[:5]}"
            
            ranking.append({
                "id": uid,
                "nome": nome,
                "level": data["level"],
                "xp": data["xp"]
            })
        
        sorted_users = sorted(ranking, key=lambda x: (x["level"], x["xp"]), reverse=True)
        
        # Posição do usuário
        user_id = str(interaction.user.id)
        position = next((i+1 for i, u in enumerate(sorted_users) if u["id"] == user_id), None)
        
        embed = create_rank_embed(sorted_users, position)
        await interaction.response.send_message(embed=embed)
    
    # ==========================
    # COMANDO: /fixar_chat
    # ==========================
    @bot.tree.command(name="fixar_chat", description="Fixa o canal para o bot")
    async def fixar_chat(interaction: discord.Interaction):
        bot.fixed_channel_id = interaction.channel.id
        embed = discord.Embed(
            title="✅ Canal Fixado!",
            description=f"Canal {interaction.channel.mention} será usado para notificações.",
            color=discord.Color.green()
        )
        await interaction.response.send_message(embed=embed)
    
    # ==========================
    # COMANDO: /sobre
    # ==========================
    @bot.tree.command(name="sobre", description="Informações sobre o bot")
    async def sobre(interaction: discord.Interaction):
        embed = create_sobre_embed()
        await interaction.response.send_message(embed=embed)
    
    # ==========================
    # COMANDO: /ajuda
    # ==========================
    @bot.tree.command(name="ajuda", description="Mostra todos os comandos")
    async def ajuda(interaction: discord.Interaction):
        embed = create_ajuda_embed()
        await interaction.response.send_message(embed=embed)
    
    # ==========================
    # COMANDO: /cancelar
    # ==========================
    @bot.tree.command(name="cancelar", description="Cancela o treino atual")
    async def cancelar(interaction: discord.Interaction):
        if interaction.user.id in bot.active_trainings:
            training = bot.active_trainings[interaction.user.id]
            if training["bot_message"]:
                try:
                    await training["bot_message"].delete()
                except:
                    pass
            del bot.active_trainings[interaction.user.id]
            await interaction.response.send_message("✅ Treino cancelado!")
        else:
            await interaction.response.send_message(
                "❌ Você não tem nenhum treino ativo!", 
                ephemeral=True
            )
    
    # Importante: retornar algo ou apenas finalizar a função
    print("✅ Comandos configurados com sucesso!")