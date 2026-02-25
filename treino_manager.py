# treino_manager.py
"""
Módulo para gerenciar os treinos interativos
"""

import asyncio
import random

class TreinoManager:
    """Gerencia os treinos interativos do bot"""
    
    def __init__(self, bot):
        self.bot = bot
    
    async def handle_response(self, message):
        """Processa resposta do usuário durante treino"""
        training = self.bot.active_trainings[message.author.id]
        current_q = training["questions"][training["current_index"]]
        
        # Determina tipo de treino
        if len(current_q) == 2:  # Treino de kana
            char, correct_answer = current_q
            is_vocab = False
        else:  # Treino de vocabulário
            palavra_pt, dados, tipo = current_q
            char = palavra_pt
            correct_answer = dados[tipo]
            is_vocab = True
        
        user_answer = message.content.lower().strip()
        is_correct = user_answer == correct_answer.lower()
        
        # Atualiza estatísticas
        user_id = str(message.author.id)
        if user_id not in self.bot.user_stats:
            self.bot.user_stats[user_id] = {"acertos": 0, "erros": 0}
        
        stats = self.bot.user_stats[user_id]
        
        # Processa resultado
        if is_correct:
            training["correct"].append(char)
            stats["acertos"] += 1
            xp_ganho = 15 if is_vocab else 10  # Vocabulário dá mais XP
            result_text = await self._processar_acerto(user_id, char, correct_answer, xp_ganho)
        else:
            training["wrong"].append(char)
            stats["erros"] += 1
            result_text = f"❌ **Errado!** `{char}` = {correct_answer} (você digitou: {user_answer})"
        
        self.bot.user_stats[user_id] = stats
        self.bot.save_data()
        
        # Feedback visual
        await self._enviar_feedback(message, result_text)
        
        # Avança treino
        training["current_index"] += 1
        if training["current_index"] < len(training["questions"]):
            await self._proxima_pergunta(message.author.id, message.channel)
        else:
            await self._finalizar_treino(message.author.id, message.channel)
    
    async def _processar_acerto(self, user_id, char, answer, xp_ganho):
        """Processa acerto e ganho de XP"""
        if user_id not in self.bot.user_xp:
            self.bot.user_xp[user_id] = {"xp": 0, "level": 1}
        
        old_level = self.bot.user_xp[user_id]["level"]
        self.bot.user_xp[user_id]["xp"] += xp_ganho
        self.bot.user_xp[user_id]["level"] = 1 + (self.bot.user_xp[user_id]["xp"] // 100)
        
        result = f"✅ **Correto!** `{char}` = {answer} (+{xp_ganho} XP)"
        if self.bot.user_xp[user_id]["level"] > old_level:
            result += f" 🎉 **LEVEL UP!** Nível {self.bot.user_xp[user_id]['level']}!"
        
        return result
    
    async def _enviar_feedback(self, message, text):
        """Envia feedback temporário"""
        result_msg = await message.channel.send(text)
        
        try:
            await message.delete()
        except:
            pass
        
        await asyncio.sleep(1.5)
        
        try:
            await result_msg.delete()
        except:
            pass
    
    async def _proxima_pergunta(self, user_id, channel):
        """Envia próxima pergunta"""
        training = self.bot.active_trainings[user_id]
        current_q = training["questions"][training["current_index"]]
        
        # Formata pergunta
        if len(current_q) == 2:  # Treino de kana
            char, _ = current_q
            pergunta = f"**{char}**"
        else:  # Treino de vocabulário
            palavra_pt, _, tipo = current_q
            tipo_nome = {"romaji": "romaji", "hiragana": "hiragana", "katakana": "katakana"}[tipo]
            pergunta = f"**{palavra_pt.capitalize()}** (escreva em {tipo_nome})"
        
        progresso = f"**[{training['current_index'] + 1}/{len(training['questions'])}]** "
        stats = f"✅ {len(training['correct'])} | ❌ {len(training['wrong'])}"
        texto = f"{progresso} {pergunta} {stats}"
        
        # Remove mensagem anterior
        if training["bot_message"]:
            try:
                await training["bot_message"].delete()
            except:
                pass
        
        training["bot_message"] = await channel.send(texto)
        training["current_user"] = user_id
    
    async def _finalizar_treino(self, user_id, channel):
        """Finaliza treino e mostra resultados"""
        training = self.bot.active_trainings[user_id]
        
        if training["bot_message"]:
            try:
                await training["bot_message"].delete()
            except:
                pass
        
        total = len(training["correct"]) + len(training["wrong"])
        
        if total == 0:
            final = "❌ Nenhuma questão respondida!"
        else:
            percent = (len(training["correct"]) / total) * 100
            
            resultado = [
                "🏆 **TREINO CONCLUÍDO!**",
                f"✅ Acertos: {len(training['correct'])}",
                f"❌ Erros: {len(training['wrong'])}",
                f"📊 Aproveitamento: {percent:.1f}%"
            ]
            
            if training["wrong"]:
                erros = ", ".join([f"`{c}`" for c in training["wrong"][:10]])
                if len(training["wrong"]) > 10:
                    erros += f" e mais {len(training['wrong']) - 10}"
                resultado.append(f"❌ Que errou: {erros}")
            
            final = "\n".join(resultado)
        
        await channel.send(final)
        del self.bot.active_trainings[user_id]
    
    def iniciar_treino(self, user_id, perguntas):
        """Inicia um novo treino"""
        self.bot.active_trainings[user_id] = {
            "questions": perguntas,
            "current_index": 0,
            "bot_message": None,
            "correct": [],
            "wrong": [],
            "current_user": user_id
        }

# Função de teste (opcional)
if __name__ == "__main__":
    print("✅ Arquivo treino_manager.py carregado corretamente!")
    print("Classe TreinoManager disponível!")