import os
import sys
from llama_cpp import Llama

class CerebroDigital:
    def __init__(self):
        caminho_modelo = os.path.join("modelos", "ia_compacta.gguf")
        
        if not os.path.exists(caminho_modelo):
            print(f"❌ ERRO: Modelo não encontrado em {caminho_modelo}")
            sys.exit(1)

        print("🧠 Carregando IA Local (Qwen 2.5 - Memória Expandida)...")
        
        # AUMENTO DE MEMÓRIA: De 2048 para 8192 tokens
        # Isso permite ler ~20 páginas de texto de uma vez.
        self.llm = Llama(
            model_path=caminho_modelo,
            n_ctx=8192,      
            n_threads=4,     
            verbose=False    
        )
    
    # Adicione este método dentro da classe CerebroDigital em cerebro.py
    def auditar_conformidade(self, caso_usuario, regras_norma):
        # Transforma a lista de regras em texto
        texto_regras = "\n\n".join(regras_norma)

        prompt = f"""<|im_start|>system
Você é um Auditor de Conformidade Rígido.
Sua tarefa é fazer uma ANÁLISE DE GAP (Discrepâncias).

Compare o CASO DO USUÁRIO com as REGRAS NORMATIVAS.
Para cada requisito da norma, verifique se o usuário cumpre.

Saída Obrigatória (neste formato):
1. [Requisito da Lei]: [Status: CUMPRE / NÃO CUMPRE / INDEFINIDO]
   - Motivo: (Explicação breve)

VEREDITO FINAL: (Aprovado ou Reprovado)
<|im_end|>
<|im_start|>user
REGRAS NORMATIVAS (O que a lei exige):
{texto_regras}

CASO DO USUÁRIO (O que aconteceu):
{caso_usuario}
<|im_end|>
<|im_start|>assistant
"""
        output = self.llm(
            prompt,
            max_tokens=800,
            temperature=0.1, 
            stop=["<|im_end|>"],
            echo=False
        )
        return output['choices'][0]['text'].strip()

    def pensar(self, pergunta, trechos_contexto):
        contexto_unificado = "\n\n---\n\n".join(trechos_contexto)

        prompt = f"""<|im_start|>system
Você é um Auditor Jurídico. Responda usando APENAS o contexto abaixo.
Se for uma tabela, procure com atenção a linha correspondente.
<|im_end|>
<|im_start|>user
CONTEXTO:
{contexto_unificado}

PERGUNTA: 
{pergunta}
<|im_end|>
<|im_start|>assistant
"""
        output = self.llm(
            prompt,
            max_tokens=600,
            temperature=0.1,
            stop=["<|im_end|>"],
            echo=False
        )
        return output['choices'][0]['text'].strip()
