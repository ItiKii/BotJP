# utils.py
"""
Módulo com funções utilitárias para o bot
"""

import discord
import random

def create_kana_embed(title, kana_dict):
    """Cria um embed bonito para mostrar listas de kana"""
    description = ""
    for i, (kana, romaji) in enumerate(kana_dict.items(), 1):
        description += f"`{i:2d}` **{kana}** → {romaji}\n"
        if i % 10 == 0:
            description += "\n"
    
    embed = discord.Embed(
        title=f"📚 {title}",
        description=description[:4096],  # Limite de caracteres do Discord
        color=discord.Color.blue()
    )
    embed.set_footer(text=f"Total: {len(kana_dict)} caracteres")
    return embed

def create_vocabulario_embed(palavra_pt, dados, tipo, categoria_nome):
    """Cria um embed para mostrar vocabulário"""
    embed = discord.Embed(
        title=f"📚 {categoria_nome}",
        description=f"**Português:** {palavra_pt.capitalize()}",
        color=discord.Color.purple()
    )
    
    formatos = {
        "romaji": "🇯🇵 Romaji",
        "hiragana": "🌸 Hiragana", 
        "katakana": "🗾 Katakana"
    }
    
    embed.add_field(
        name=f"📖 {formatos[tipo]}:",
        value=f"```{dados[tipo]}```",
        inline=False
    )
    
    # Mostra outras formas
    outras = []
    for fmt in ["romaji", "hiragana", "katakana"]:
        if fmt != tipo:
            outras.append(f"**{formatos[fmt]}:** {dados[fmt]}")
    
    if outras:
        embed.add_field(
            name="📚 Outras formas:",
            value="\n".join(outras),
            inline=False
        )
    
    return embed

def create_stats_embed(user, stats, xp_data):
    """Cria embed com estatísticas do usuário"""
    total = stats["acertos"] + stats["erros"]
    aproveitamento = (stats["acertos"] / total * 100) if total > 0 else 0
    
    xp_atual = xp_data["xp"] % 100
    xp_proximo = 100
    
    embed = discord.Embed(
        title=f"📊 Estatísticas de {user.name}",
        color=discord.Color.gold()
    )
    
    embed.add_field(name="✅ Acertos", value=str(stats["acertos"]), inline=True)
    embed.add_field(name="❌ Erros", value=str(stats["erros"]), inline=True)
    embed.add_field(name="📈 Aproveitamento", value=f"{aproveitamento:.1f}%", inline=True)
    embed.add_field(name="🎚️ Nível", value=str(xp_data["level"]), inline=True)
    embed.add_field(name="✨ XP Total", value=str(xp_data["xp"]), inline=True)
    
    # Barra de progresso
    bar_size = 10
    filled = int((xp_atual / xp_proximo) * bar_size)
    bar = "🟩" * filled + "⬜" * (bar_size - filled)
    embed.add_field(name="📊 Progresso", value=f"{bar} {xp_atual}/{xp_proximo} XP", inline=False)
    
    return embed

def create_rank_embed(sorted_users, user_position=None):
    """Cria embed com ranking de usuários"""
    embed = discord.Embed(
        title="🏆 Ranking de Usuários",
        description="Top 10 por nível e XP",
        color=discord.Color.gold()
    )
    
    rank_text = ""
    medals = ["🥇", "🥈", "🥉", "📌", "📌", "📌", "📌", "📌", "📌", "📌"]
    
    for i, user_data in enumerate(sorted_users[:10], 1):
        medal = medals[i-1]
        rank_text += f"{medal} **{i}.** {user_data['nome']} | Nível {user_data['level']} | {user_data['xp']} XP\n"
    
    embed.description = rank_text
    
    if user_position:
        embed.set_footer(text=f"Sua posição: {user_position}º lugar")
    
    return embed

def create_ajuda_embed():
    """Cria embed com lista de comandos"""
    embed = discord.Embed(
        title="📋 Comandos da Danada-san",
        description="Todos os comandos disponíveis:",
        color=discord.Color.green()
    )
    
    comandos = [
        ("🎯 **/vocabulario**", "Treina palavras em japonês (cores, números, etc)"),
        ("🌸 **/treinar_kana**", "Treina caracteres Hiragana/Katakana"),
        ("⚙️ **/treinar_personalizado**", "Treina caracteres específicos por números"),
        ("🔍 **/buscar_palavra**", "Busca uma palavra em japonês"),
        ("📚 **/mostrar**", "Mostra lista completa de caracteres"),
        ("🇯🇵 **/hiraganas_iniciante**", "Mostra tabela de hiraganas"),
        ("📊 **/stats**", "Suas estatísticas"),
        ("🏆 **/rank**", "Ranking global"),
        ("📌 **/fixar_chat**", "Fixa o canal para o bot"),
        ("ℹ️ **/sobre**", "Informações do bot"),
        ("❓ **/ajuda**", "Mostra este menu"),
        ("⏹️ **/cancelar**", "Cancela o treino atual"),
    ]
    
    for nome, desc in comandos:
        embed.add_field(name=nome, value=desc, inline=False)
    
    return embed

def create_sobre_embed():
    """Cria embed com informações do bot"""
    embed = discord.Embed(
        title="🤖 Sobre a Danada-san",
        description="Sua assistente completa para aprender japonês! 🇯🇵",
        color=discord.Color.blue()
    )
    
    embed.add_field(
        name="📚 **Funcionalidades**",
        value=(
            "• Listas completas de Hiragana/Katakana\n"
            "• Treinos interativos de vocabulário\n"
            "• Sistema de XP e Níveis\n"
            "• Ranking global\n"
            "• Estatísticas detalhadas\n"
            "• Busca de palavras\n"
            "• Treinos personalizados\n"
            "• Mensagens auto-limpantes"
        ),
        inline=False
    )
    
    embed.add_field(
        name="🎯 **Como usar**",
        value=(
            "• `/vocabulario` - Treine palavras\n"
            "• `/treinar_kana` - Treine caracteres\n"
            "• Digite a resposta no chat\n"
            "• O resultado aparece e é apagado\n"
            "• Ganhe XP a cada acerto!"
        ),
        inline=False
    )
    
    embed.set_footer(text="Desenvolvido com 💚 para estudantes de japonês")
    return embed

def create_hiragana_tabela_embed():
    """Cria embed com tabela de hiraganas"""
    embed = discord.Embed(
        title="🇯🇵 Hiraganas para Iniciantes",
        description="```"
        "Linha A:  あ(a) い(i) う(u) え(e) お(o)\n"
        "Linha K:  か(ka) き(ki) く(ku) け(ke) こ(ko)\n"
        "Linha S:  さ(sa) し(shi) す(su) せ(se) そ(so)\n"
        "Linha T:  た(ta) ち(chi) つ(tsu) て(te) と(to)\n"
        "Linha N:  な(na) に(ni) ぬ(nu) ね(ne) の(no)\n"
        "Linha H:  は(ha) ひ(hi) ふ(fu) へ(he) ほ(ho)\n"
        "Linha M:  ま(ma) み(mi) む(mu) め(me) も(mo)\n"
        "Linha Y:  や(ya) ゆ(yu) よ(yo)\n"
        "Linha R:  ら(ra) り(ri) る(ru) れ(re) ろ(ro)\n"
        "Linha W:  わ(wa) を(wo) ん(n)\n"
        "\n=== COM DAKUTEN ===\n"
        "G/Z/D:    が(ga) ぎ(gi) ぐ(gu) げ(ge) ご(go)\n"
        "Z:        ざ(za) じ(ji) ず(zu) ぜ(ze) ぞ(zo)\n"
        "D:        だ(da) ぢ(ji) づ(zu) で(de) ど(do)\n"
        "B:        ば(ba) び(bi) ぶ(bu) べ(be) ぼ(bo)\n"
        "P:        ぱ(pa) ぴ(pi) ぷ(pu) ぺ(pe) ぽ(po)```",
        color=discord.Color.blue()
    )
    embed.set_footer(text="Use /treinar_kana para praticar!")
    return embed

# Função de teste (opcional)
if __name__ == "__main__":
    print("✅ Arquivo utils.py carregado corretamente!")
    print("Funções disponíveis:")
    print("- create_kana_embed")
    print("- create_vocabulario_embed")
    print("- create_stats_embed")
    print("- create_rank_embed")
    print("- create_ajuda_embed")
    print("- create_sobre_embed")
    print("- create_hiragana_tabela_embed")