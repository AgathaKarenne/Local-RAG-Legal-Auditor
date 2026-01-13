import os
import time
from ragatouille import RAGPretrainedModel
from gerenciador_cache import CacheInteligente
from cerebro import CerebroDigital
import config

# Cores
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"
RED = "\033[91m"
MAGENTA = "\033[95m"

def extrair_palavras_chave(pergunta):
    stopwords = ["qual", "o", "a", "os", "as", "de", "do", "da", "em", "para", "que", "é", "indice", "valor"]
    palavras = pergunta.replace("?", "").replace(".", "").split()
    return [p for p in palavras if len(p) > 3 and p.lower() not in stopwords]

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{BLUE}=============================================={RESET}")
    print(f"{BLUE}🔒 AUDITOR (DEEP RETRIEVAL K=100){RESET}")
    print(f"{BLUE}=============================================={RESET}\n")

    path_indice = os.path.join(os.getcwd(), ".ragatouille/colbert/indexes/indice_universal_v1")
    if not os.path.exists(path_indice):
        print(f"{RED}❌ Índice não encontrado!{RESET}")
        return
    rag = RAGPretrainedModel.from_index(path_indice)

    cache = CacheInteligente()
    try: ai = CerebroDigital()
    except: return

    print(f"\n{GREEN}✅ SISTEMA ONLINE!{RESET}")
    print(f"{YELLOW}(Digite 'sair' para encerrar){RESET}\n")

    while True:
        pergunta = input(f"{CYAN}👤 Pergunta:{RESET} ")
        if pergunta.lower() in ['sair', 'exit', 'q']: break
        if not pergunta.strip(): continue

        inicio = time.time()

        if resp := cache.buscar(pergunta):
            print(f"\n{GREEN}⚡ [CACHE]{RESET} {resp['resposta']}\n")
            continue

        print(f"   {YELLOW}🔍 Escaneando 100 documentos (Pesca Profunda)...{RESET}")
        
        # AQUI ESTÁ A MÁGICA: k=100 para pegar até o documento #85
        resultados_brutos = rag.search(pergunta, k=100)
        
        palavras_chave = extrair_palavras_chave(pergunta)
        trechos_prioritarios = []
        trechos_normais = []
        
        if palavras_chave:
            print(f"   {MAGENTA}🎯 Alvo: {palavras_chave}{RESET}")

        for res in resultados_brutos:
            texto = res['content'].replace("\n", " ")
            fonte = res['document_metadata'].get('source')
            item = f"FONTE: {fonte}\nTEXTO: {texto}"
            
            # Se tem a palavra-chave (ex: Tabatinga), salva na lista VIP
            if any(chave.lower() in texto.lower() for chave in palavras_chave):
                trechos_prioritarios.append(item)
            # Se não tem palavra chave, ignoramos (para não encher a memória com lixo)
            # A não ser que não tenhamos palavras chaves (perguntas genéricas)
            elif not palavras_chave:
                trechos_normais.append(item)

        # Prioriza o que tem a palavra chave, depois o resto
        contexto_final = trechos_prioritarios + trechos_normais[:10] # Pega só top 10 dos genéricos
        
        chars_acumulados = 0
        trechos_ia = []
        LIMITE_SEGURO = 18000 

        for t in contexto_final:
            if chars_acumulados + len(t) < LIMITE_SEGURO:
                trechos_ia.append(t)
                chars_acumulados += len(t)
            else:
                break
        
        print(f"   {MAGENTA}📊 Filtrado: {len(trechos_ia)} trechos relevantes.{RESET}")

        if not trechos_ia:
            print(f"   {RED}⚠️ Nada encontrado com essas palavras-chave.{RESET}")
            continue

        print(f"   {BLUE}🧠 Auditor pensando...{RESET}")
        resposta = ai.pensar(pergunta, trechos_ia)

        print(f"\n{GREEN}🤖 Auditor IA:{RESET}")
        print(resposta)
        print(f"\n⏱️ Tempo: {time.time() - inicio:.2f}s")
        print("-" * 50 + "\n")
        
        cache.salvar(pergunta, resposta, ["V6 Deep"])

if __name__ == "__main__":
    main()
