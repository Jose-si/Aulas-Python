import requests


def download_arquivo(url, nome_arquivo):
    resposta = requests.get(url)
    if resposta.status_code == 200:
        with open(nome_arquivo, "wb") as arquivo:
            arquivo.write(resposta.content)
        print(f"Arquivo {nome_arquivo} baixado com sucesso!")
    else:
        print(f"Falha ao baixar {nome_arquivo}. Status: {resposta.status_code}")

# URLs dos anexos
url_anexo_1 = "https://www.gov.br/ans/pt-br/acesso-a-informacao/participacao-da-sociedade/atualizacao-do-rol-de-procedimentos/Anexo_I_Rol_2021RN_465.2021_RN627L.2024.pdf"
url_anexo_2 = "https://www.gov.br/ans/pt-br/acesso-a-informacao/participacao-da-sociedade/atualizacao-do-rol-de-procedimentos/Anexo_II_DUT_2021_RN_465.2021_RN628.2025_RN629.2025.pdf"

# Nomes locais para salvar os arquivos
nome_anexo_1 = "Anexo_I.pdf"
nome_anexo_2 = "Anexo_II.pdf"

# Download dos PDFs
download_arquivo(url_anexo_1, nome_anexo_1)
download_arquivo(url_anexo_2, nome_anexo_2)

# Compactação dos arquivos em um único arquivo ZIP
def compactar_arquivos(arquivos, nome_zip):
    with zipfile.ZipFile(nome_zip, "w") as zipf:
        for arquivo in arquivos:
            zipf.write(arquivo, os.path.basename(arquivo))
    print(f"Arquivos compactados em {nome_zip}!")

compactar_arquivos([nome_anexo_1, nome_anexo_2], "Anexos.zip")


import PyPDF2
import pandas as pd
import zipfile
import os

# 2.1. Extração de dados da tabela no PDF
def extrair_dados_pdf(caminho_pdf):
    dadoss = []
    with open(caminho_pdf, "rb") as arquivo_pdf:
        leitor_pdf = PyPDF2.PdfReader(arquivo_pdf)
        for pagina in leitor_pdf.pages:
            texto = pagina.extract_text()
            linhas = texto.split("\n")
            for linha in linhas:
                dadoss.append(linha.split("\t"))  # Assumindo tabulação como delimitador
    return dadoss

# 2.2. Salvar dados em CSV
def salvar_dados_csv(dadoss, caminhocsv):
    colunas = ["Código", "Descrição", "OD", "AMB"]  # Ajuste conforme o formato do PDF
    df = pd.DataFrame(dadoss, columns=colunas)

    # 2.4. Substituir abreviações OD e AMB
    df["OD"] = df["OD"].replace({"OD": "Odontológico"})  # Ajuste conforme o rodapé do PDF
    df["AMB"] = df["AMB"].replace({"AMB": "Ambulatorial"})  # Ajuste conforme o rodapé do PDF

    df.to_csv(caminhocsv, index=False, encoding="utf-8")

# 2.3. Compactar arquivo CSV
def compactar_para_zip(caminhocsv, nome_zip):
    with zipfile.ZipFile(nome_zip, "w") as zipf:
        zipf.write(caminhocsv, os.path.basename(caminhocsv))
    os.remove(caminhocsv)  # Exclui o CSV após compactação

# Caminhos dos arquivos
caminho_pdf_anexo_1 = "Anexo_I.pdf"
caminho_csv = "dados.csv"
nome_zip_csv = "Teste_seu_nome.zip"  # Substitua "seu_nome" pelo seu nome

# Execução
dados = extrair_dados_pdf(caminho_pdf_anexo_1)
salvar_dados_csv(dados, caminho_csv)
compactar_para_zip(caminho_csv, nome_zip_csv)

print(f"Processo de transformação concluído! Arquivo compactado criado: {nome_zip_csv}")
