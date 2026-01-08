# Projeto de Orquestração de LLMs com LangChain e Gemini

Este projeto demonstra a criação de um agente orquestrador utilizando LangChain e o modelo de linguagem Gemini da Google. O agente é capaz de utilizar diferentes ferramentas para executar tarefas, como análise de imagens e explicações de conceitos.

## Tecnologias Utilizadas

- **Python 3.12**
- **LangChain**: Framework para desenvolvimento de aplicações com modelos de linguagem.
- **Google Gemini**: Modelo de linguagem da Google (especificamente o `gemini-flash`).
- **python-dotenv**: Para gerenciamento de chaves de API em variáveis de ambiente.

## O que foi abordado

- **Criação de um agente orquestrador**: O `orquestrador.py` centraliza a lógica do agente, utilizando o `create_react_agent` do LangChain.
- **Definição e uso de ferramentas (Tools)**:
    - `ferramenta_analisadora_imagem.py`: Uma ferramenta customizada para analisar o conteúdo de imagens.
    - `ferramenta_explicadora.py`: Uma ferramenta para fornecer explicações sobre um determinado assunto.
- **Integração com a API do Gemini**: A conexão com o modelo Gemini é feita através da biblioteca `langchain-google-genai`.
- **Execução de tarefas**: O `main.py` mostra exemplos de como invocar o agente para realizar diferentes tarefas, como analisar uma imagem local e solicitar uma explicação.

## Como executar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/carvalhocaio/python-gemini-orquestrando-llms-langchain
   cd python-gemini-orquestrando-llms-langchain
   ```

2. **Crie um ambiente virtual e instale as dependências com UV:**
   ```bash
   uv venv
   source .venv/bin/activate
   uv sync
   ```
   *Nota: O comando `uv sync` sincroniza as dependências do `pyproject.toml` com o ambiente virtual.*

3. **Configure suas chaves de API:**
   - Crie um arquivo chamado `.env` na raiz do projeto.
   - Adicione sua chave da API do Gemini ao arquivo. Você pode gerar uma chave no [Google AI Studio](https://aistudio.google.com/app/apikey).
     ```
     GEMINI_API_KEY="SUA_CHAVE_API_AQUI"
     ```
   - O projeto atualmente utiliza apenas a API do Gemini. Caso queira estender para outros modelos, como o da Maritaca, você pode adicionar a chave correspondente aqui. Gere sua chave em [Maritaca AI](https://maritaca.ai/).
     ```
     MARITACA_API_KEY="SUA_CHAVE_API_AQUI"
     ```
   - O arquivo `my_keys.py` está configurado para ler estas variáveis de ambiente.

4. **Execute o projeto:**
   O arquivo `main.py` contém exemplos de uso do agente. Para executá-lo:
   ```bash
   python main.py
   ```

   Você verá no console a saída do agente analisando a imagem `dados/exemplo_grafico.jpg` e, em seguida, explicando o que são desvios condicionais.
