import os
import shutil
import glob
from docling.document_converter import DocumentConverter
from langchain.text_splitter import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from ragatouille import RAGPretrainedModel
import config

def ingestao_universal():
    print(f"🌎 Iniciando Ingestão Universal Multi-PDF...")

    # Garante que a pasta existe
    if not os.path.exists("data"):
        os.makedirs("data")
    
    # Busca todos os PDFs
    arquivos_pdf = glob.glob("data/*.pdf")
    
    if not arquivos_pdf:
        print("❌ Nenhum arquivo .pdf encontrado na pasta 'data/'. Adicione arquivos lá!")
        return [], [], []

    print(f"📂 Encontrados {len(arquivos_pdf)} documentos.")

    # Configuração dos Cabeçalhos para Markdown
    headers_to_split_on = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
    ]

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=400,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    textos_indexar = []
    ids = []
    metadados = []
    doc_id = 0

    for pdf_path in arquivos_pdf:
        nome_arquivo = os.path.basename(pdf_path)
        print(f"   -> 🔨 Processando: {nome_arquivo}...")
        
        try:
            # 1. Converte PDF para Markdown com Docling
            converter = DocumentConverter()
            doc = converter.convert(pdf_path)
            md_text = doc.document.export_to_markdown()
            
            # 2. Divide por cabeçalhos (seções da lei)
            markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
            md_header_splits = markdown_splitter.split_text(md_text)
            
            # 3. Divide em chunks menores para a IA
            splits = text_splitter.split_documents(md_header_splits)

            for split in splits:
                # Monta contexto hierárquico (Ex: Título > Capítulo > Artigo)
                contexto = " > ".join(filter(None, [
                    split.metadata.get("Header 1"),
                    split.metadata.get("Header 2"),
                    split.metadata.get("Header 3")
                ]))
                
                conteudo = split.page_content
                
                # Formata texto final com metadados explícitos para o ColBERT
                texto_final = f"FONTE: {nome_arquivo}\nCONTEXTO: {contexto}\n---\nCONTEÚDO: {conteudo}"
                
                textos_indexar.append(texto_final)
                ids.append(str(doc_id))
                metadados.append({"original_text": conteudo, "source": nome_arquivo})
                doc_id += 1
                
        except Exception as e:
            print(f"   ❌ Erro em {nome_arquivo}: {e}")

    print(f"✅ Processamento Concluído: {len(textos_indexar)} blocos de texto prontos.")
    return textos_indexar, ids, metadados

def main():
    # Limpa índice antigo para evitar corrupção
    path_indice_antigo = os.path.join(".ragatouille", "colbert", "indexes", config.NOME_INDICE)
    if os.path.exists(path_indice_antigo):
        print("🧹 Removendo índice antigo...")
        try: shutil.rmtree(path_indice_antigo)
        except: pass

    # Executa leitura dos PDFs
    filhos, ids, metas = ingestao_universal()

    if not filhos:
        print("⚠️ Ingestão cancelada por falta de documentos.")
        return

    print(f"🧠 Criando Novo Índice (Isso pode demorar um pouco)...")
    
    # Cria o modelo e indexa
    rag = RAGPretrainedModel.from_pretrained(config.COLBERT_MODEL)
    
    rag.index(
        collection=filhos,
        document_ids=ids,
        document_metadatas=metas,
        index_name=config.NOME_INDICE,
        max_document_length=512,
        split_documents=False,
        overwrite_index=True
    )
    print("🚀 SUCESSO! Índice Universal Criado.")

if __name__ == "__main__":
    main()
