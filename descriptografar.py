#!/usr/bin/env python3
from cryptography.fernet import Fernet
import os

# 1. Carregar chave existente
def carregar_chave():
    return open("chave.key", "rb").read()

# 2. Descriptografar um único arquivo
def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados_encriptados = file.read()
    dados = f.decrypt(dados_encriptados)
    with open(arquivo, "wb") as file:
        file.write(dados)

# 3. Encontrar arquivos dentro da pasta
def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome not in ["chave.key", "ransoware.py"]:
                lista.append(caminho)
    return lista

# 4. Execução principal
def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")

    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)

    print("Arquivos restaurados com sucesso.")

if __name__ == "__main__":
    main()
