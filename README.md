# English Coach IA

Web app de aprendizado de inglês com IA.

## Como usar

1. **Clone o repositório**
   ```bash
   git clone https://github.com/seu-usuario/english-coach.git
   cd english-coach
   ```

2. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure as variáveis de ambiente**
   Copie o arquivo `.env.example` para `.env` e preencha com sua chave da API OpenRouter:
   ```bash
   cp .env.example .env
   ```
   Edite o arquivo `.env` e adicione sua chave:
   ```
   OPENROUTER_API_KEY=sua_chave_aqui
   ```

4. **Execute a aplicação**
   ```bash
   python app.py
   ```

5. **Acesse no navegador**
   Abra seu navegador e acesse: http://localhost:5000

## Estrutura do projeto

- `app.py` - Aplicação Flask principal
- `prompts.py` - Prompts do professor por nível
- `templates/` - Páginas HTML
  - `index.html` - Home com proposta de valor
  - `test.html` - Perguntas do teste de nível
  - `result.html` - Resultado + início da conversa
  - `chat.html` - Interface de conversa
- `requirements.txt` - Dependências do projeto
- `.env.example` - Exemplo de variáveis de ambiente

## Funcionalidades

- Teste de nível com 10 perguntas de múltipla escolha
- Classificação em Básico, Intermediário ou Avançado
- Chat com professor de IA adaptativo que corrige erros em tempo real
- Explicações em português para facilitar o aprendizado
- Histórico da conversa mantido na sessão Flask

## Tecnologias utilizadas

- Python 3.10+ com Flask
- API da Anthropic via OpenRouter
- HTML + CSS puro (sem framework JS)
- Sessões Flask para manter contexto da conversa

## Licença

Este projeto está sob a licença MIT.