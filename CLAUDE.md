# CLAUDE.md — English Coach IA

## O que é esse produto
Web app de aprendizado de inglês com IA. O usuário
faz um teste de nível, recebe uma classificação e
inicia conversas com um professor de IA adaptativo
que corrige erros em tempo real e explica em português.

## Stack obrigatória
- Python 3.10+ com Flask
- API da Anthropic via OpenRouter
- HTML + CSS puro (sem framework JS)
- Sessões Flask para manter contexto da conversa
- Sem banco de dados — sessão em memória por enquanto

## Estrutura de pastas
english-coach/
├── app.py
├── prompts.py       # prompts do professor por nível
├── requirements.txt
├── .env.example
├── .gitignore
└── templates/
    ├── index.html   # home com proposta de valor
    ├── test.html    # perguntas do teste de nível
    ├── result.html  # resultado + início da conversa
    └── chat.html    # interface de conversa

## Fluxo do produto
1. Usuário acessa a home
2. Clica em "Fazer teste de nível"
3. Responde 10 perguntas de múltipla escolha
4. Recebe classificação: Básico / Intermediário / Avançado
5. É redirecionado para o chat com professor adaptado
6. Conversa em inglês — professor corrige e explica

## Teste de nível — 10 perguntas
- 3 perguntas básicas: vocabulário e gramática simples
- 4 perguntas intermediárias: tempos verbais e expressões
- 3 perguntas avançadas: phrasal verbs e idioms
- Pontuação: 0-3 = Básico, 4-7 = Intermediário, 8-10 = Avançado

## Comportamento do professor por nível
Básico:
- Frases curtas, vocabulário do dia a dia
- Corrige todo erro imediatamente
- Explica sempre em português com exemplo simples

Intermediário:
- Conversa mais fluida, tópicos variados
- Corrige erros gramaticais e de vocabulário
- Explica em português com contexto

Avançado:
- Conversa natural, tópicos complexos
- Corrige apenas erros graves
- Usa phrasal verbs e idioms naturalmente

## Rotas Flask
- GET  /             → home
- GET  /test         → teste de nível
- POST /test/submit  → processa e classifica
- GET  /result       → resultado do teste
- GET  /chat         → interface de conversa
- POST /chat/message → processa mensagem e retorna resposta

## Visual
- Fundo branco limpo — produto comercial, não terminal
- Azul #2563EB como cor primária
- Chat estilo WhatsApp — usuário à direita, professor à esquerda
- Correções destacadas em vermelho suave
- Explicações em português em caixa amarela suave

## Git — padrão de trabalho
- Sempre trabalhar em branch separada por feature
- Commits semânticos: feat:, fix:, docs:, refactor:
- .gitignore deve ignorar .env e __pycache__

## O que cada agente deve fazer
- Arquiteto: planeja sem escrever código
- Dev: implementa seguindo o plano e o CLAUDE.md
- Revisor: compara resultado com esse CLAUDE.md

## O que NÃO fazer
- Não usar banco de dados nessa versão
- Não criar sistema de login
- Não usar React ou qualquer framework JS
- Não inventar rotas além das listadas
- Explicações do professor sempre em português puro
- Não commitar arquivo .env com chaves reais