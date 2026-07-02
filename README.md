# 🔓 PDF Removedor de Senha

Ferramenta poderosa em Python para remover senhas de arquivos PDF protegidos usando brute-force inteligente com máscara.

Perfeita para extratos bancários, documentos pessoais e PDFs com senhas conhecidas parcialmente.

## ✨ Funcionalidades

- **Máscara inteligente** — Ex: `1234????`
- **Instalação automática** de dependências
- **Multi-threading** (usa todos os núcleos do processador)
- **Salvamento de progresso** (continua se for interrompido)
- **Interface amigável** com barra de progresso
- **Suporte a vários tipos de senha** (números, alfanumérico, etc)

## 🚀 Como usar

1. Coloque seu PDF na pasta do script
2. Execute:

```powershell
python brute_foce.py
```

3. Siga as instruções na tela:

- Digite a máscara da senha (use `?` para caracteres desconhecidos)
- Escolha o tipo de caracteres a serem testados
- O script encontrará a senha e salvará o PDF desbloqueado

## 🛠️ Requisitos

- Python 3.6 ou superior
- pypdf
- tqdm

## 📝 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.  
