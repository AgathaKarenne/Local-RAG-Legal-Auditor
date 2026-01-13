# 🔒 Auditor Jurídico IA (Local RAG)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Architecture](https://img.shields.io/badge/Architecture-RAG-orange)
![Privacy](https://img.shields.io/badge/Privacy-100%25%20Offline-green)
![Status](https://img.shields.io/badge/Status-Prototype-yellow)

## 📄 Sobre o Projeto

Este projeto é um **Assistente de Auditoria Jurídica e Compliance** desenvolvido para operar em ambientes de alta segurança (Air-gapped ou restritos). Diferente de soluções tradicionais que dependem de APIs em nuvem (como OpenAI/GPT), este sistema roda **100% localmente**, garantindo que nenhum dado sensível saia da infraestrutura da organização.

O sistema utiliza uma arquitetura **RAG (Retrieval-Augmented Generation)** avançada para ingerir documentos regulatórios (PDFs), criar índices semânticos e responder perguntas complexas com precisão, citando as fontes exatas (Artigos, Leis, Instruções Normativas).

## 🚀 Funcionalidades Principais

* **Busca Híbrida Profunda (Deep Retrieval):** Implementação de busca semântica (ColBERT) combinada com filtros de palavras-chave, capaz de encontrar informações granulares (ex: índices em tabelas longas) em documentos extensos.
* **Roteamento Semântico (Agentic RAG):** Um agente classificador identifica a intenção da pergunta (ex: Salarial vs. Administrativo) e direciona a busca apenas para os normativos pertinentes, reduzindo alucinações.
* **Análise de Discrepâncias (Gap Analysis):** Módulo capaz de comparar um relato fático (caso de uso) com a norma vigente, apontando automaticamente os requisitos não cumpridos.
* **Privacidade Total:** Todo o processamento (Embeddings + Inferência) é feito na CPU/GPU local.
* **Citação de Fontes:** As respostas da IA indicam estritamente o documento e o trecho de onde a informação foi extraída.

## 🛠️ Stack Tecnológica

* **Linguagem:** Python 3.12
* **LLM (Cérebro):** Qwen 2.5 (1.5B e 7B parameters) via `llama-cpp-python` (GGUF).
* **Retrieval (Busca):** Ragatouille (ColBERTv2) para indexação multi-vetorial.
* **Processamento de Dados:** Docling (para extração estruturada de PDFs e Tabelas).
* **Orquestração:** Scripts Python modulares para ingestão, cache e inferência.

## ⚙️ Arquitetura

O fluxo de dados segue o pipeline abaixo:

1.  **Ingestão:** PDFs são convertidos em Markdown estruturado (preservando tabelas).
2.  **Indexação:** O modelo ColBERT cria representações vetoriais dos trechos.
3.  **Consulta:**
    * *Step A:* O "Router" decide qual coleção de documentos consultar.
    * *Step B:* O sistema recupera os top-k (k=100) trechos mais relevantes.
    * *Step C:* Um algoritmo de re-ranking filtra os resultados.
4.  **Geração:** O LLM Local recebe o contexto filtrado e gera a resposta final.

## 📦 Como Executar (Demo com Dados Públicos)

*Nota: Este repositório contém apenas o código fonte e exemplos com dados públicos (ex: Constituição Federal), preservando o sigilo dos dados originais do projeto.*

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/seu-usuario/Local-RAG-Legal-Auditor.git](https://github.com/seu-usuario/Local-RAG-Legal-Auditor.git)
    cd Local-RAG-Legal-Auditor
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Baixe o Modelo (GGUF):**
    O script espera um modelo na pasta `modelos/`. Recomenda-se o Qwen 2.5 Instruct.

4.  **Execute a Ingestão (Indexação):**
    ```bash
    python ingestao_segura.py
    ```

5.  **Inicie o Auditor:**
    ```bash
    python app_auditor_hibrido.py
    ```

## ⚠️ Aviso Legal

Este projeto foi desenvolvido para fins de estudo e portfólio de Engenharia de IA. Os documentos utilizados nos exemplos deste repositório são públicos. Nenhuma informação confidencial, proprietária ou sensível foi incluída no código-fonte.

---
**Desenvolvido por [Seu Nome]**
*Engenharia de Software & IA Generativa*
