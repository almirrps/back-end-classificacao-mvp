## Projeto de Problemas de Classificação - Online Retail
Projeto back-end de apresentação MVP do Sprint Qualidade de Software, Segurança e Sistemas Inteligentes.
------------------------------
## 📌 Índice

* [Sobre o Projeto](#-sobre-o-projeto)
* [Funcionalidades](#-funcionalidades)
* [Tecnologias Utilizadas](#-tecnologias-utilizadas)
* [Pré-requisitos](#-pré-requisitos)
* [Instalação](#-instalação)
* [Como Executar](#-como-executar)
* [Acessando Documentação](#-acessando-documentação)
* [Como Contribuir](#-como-contribuir)
------------------------------
## 📖 Sobre o Projeto

Este projeto tem como objetivo criar problemas de classificação tendo como base o dataset Online Retail, que realiza a análise de cestas de compras e recompras em loja de varejo online.
------------------------------
## ✨ Funcionalidades

* 1: Carga e Exploração Inicial dos Dados
* 2: Limpeza de Dados e Engenharia de Atributos (RFM)
* 3: Análise Exploratória Visual (EDA)
* 4: Separação Treino/Teste (Holdout) e Transformação de Dados
* 5: Modelagem, Pipelines e Otimização de Hiperparâmetros
* 6: Avaliação e Comparação dos Modelos no Conjunto de Teste
* 7: Exportação do Modelo Resultante
------------------------------
## 🛠 Tecnologias Utilizadas

As principais ferramentas e bibliotecas usadas no desenvolvimento:
* [Python 3.12](https://www.python.org/downloads/release/python-3120/)
* [Flask](https://pypi.org/project/Flask/)
* [SQLAlchemy](https://www.sqlalchemy.org/)
------------------------------
## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado em sua máquina:
* Python (versão 3.x recomendada)
* Gerenciador de pacotes pip (geralmente já vem com o Python)
* (Opcional) Ambiente virtual como venv ou conda [7, 8, 9] 
------------------------------
## 🔧 Instalação

Siga os passos abaixo para configurar o ambiente de desenvolvimento:

   1. Clone o repositório: 

git clone https://github.com/almirrps/back-end-classificacao-mvp.git

python3.12 -m venv .venv
source .venv/bin/activate        # No Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Validar o modelo antes de subir a API
pytest -v

# Subir o servidor Flask na porta 4000
python app.py
------------------------------
## 🚀 Como Executar

python3.12 -m venv .venv
source .venv/bin/activate        # No Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Validar o modelo antes de subir a API
pytest -v

# Subir o servidor Flask na porta 4000
python app.py
------------------------------
## 🧪 Acessando Documentação

Para acessar a documentação do Swagger da aplicação, digite no browser de sua preferência o link abaixo:

http://localhost:4000/openapi/
------------------------------
## 🤝 Como Contribuir

Contribuições são sempre bem-vindas! Para contribuir:

   1. Faça um Fork do projeto.
   2. Crie uma Branch para sua funcionalidade (git checkout -b feature/nova-funcionalidade).
   3. Faça o Commit das suas alterações (git commit -m 'Adiciona nova funcionalidade').
   4. Faça o Push para a branch (git push origin feature/nova-funcionalidade).
   5. Abra um Pull Request.