README.md — Projeto DIO: Criptografia, Descriptografia e Keylogger

# 🔐 Projeto DIO — Criptografia, Descriptografia e Keylogger com Envio por E-mail

Este repositório contém um conjunto de scripts desenvolvidos para estudos de cibersegurança, incluindo:

✔ Criptografia de arquivos  
✔ Descriptografia de arquivos  
✔ Keylogger local  
✔ Keylogger com envio automático por e-mail  
✔ Relatório completo em PDF do projeto  

> ⚠ Aviso Legal:  
> Este projeto é destinado exclusivamente para fins educacionais, conforme atividades propostas no curso de Cibersegurança da DIO.  
> O uso indevido destes scripts em sistemas sem autorização é crime previsto no Código Penal Brasileiro (Art. 154-A).

---

## 📁 Estrutura do Projeto
Projeto DIO Cripto_Key/
│
├── src/
│ ├── criptografar.py
│ ├── descriptografar.py
│ ├── keylogger.py
│ ├── keylogger_email.py
│
├── README.md
├── requirements.txt
└── .gitignore


---

## 🚀 Funcionalidades

### 🔐 **1. Criptografia de Arquivos (criptografar.py)**
- Utiliza o módulo `cryptography.fernet`
- Cria uma chave de criptografia automaticamente
- Gera um arquivo criptografado protegido

### 🔓 **2. Descriptografia de Arquivos (descriptografar.py)**
- Reverte o processo de criptografia
- Exige a chave gerada anteriormente
- Restaura o arquivo original

---

## 🎹 **3. Keylogger Simples (keylogger.py)**

- Captura teclas digitadas
- Registra em arquivo `log.txt`
- Ignora teclas especiais como shift, ctrl, alt etc.
- Compatível com Windows e Linux

---

## 📧 **4. Keylogger com Envio de E-mail (keylogger_email.py)**

- Captura tudo digitado pelo usuário  
- Envia os dados automaticamente a cada 60 segundos via SMTP  
- Requer configuração de e-mail e senha (com App Password do Gmail)

> Importante: a senha deve ser guardada em variáveis de ambiente para segurança (**não incluir no GitHub**).

---

## 🔧 Tecnologias Utilizadas

- Python 3.x  
- Libraries:
  - `cryptography`
  - `pynput`
  - `smtplib`
  - `email`
  - `threading`

---

## 📦 Instalação

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/Cripto_Key_DIO.git
cd Cripto_Key_DIO

Instale as dependências:
pip install -r requirements.txt

Criptografar arquivo
python src/criptografar.py

Descriptografar
python src/descriptografar.py

Executar Keylogger
python src/keylogger.py

Keylogger com Envio por E-mail
python src/keylogger_email.py

Aviso Ético

Este repositório é exclusivamente para fins educacionais e não deve ser utilizado em:

❌ Sistemas sem permissão
❌ Ambientes corporativos
❌ Atividades maliciosas

O autor não se responsabiliza por uso indevido.

✨ Autor

Fernando Andrade
Projeto desenvolvido para a formação Cybersecurity Santander da DIO.

