

text
# Fara7B Agent PRO

Agente local usando o modelo Fara‑7B para **controlar o desktop** (cliques, digitação e navegação) via `llama-cpp` e FastAPI, com captura de tela em tempo real e execução automática de ações.

> Projeto focado em experimentação com agentes de *computer use* rodando 100% localmente em Linux, sem depender de nuvem.

---

## 📌 Visão Geral

O Fara7B Agent PRO é um ambiente de testes para o modelo **Fara‑7B** (modelo agentivo da Microsoft voltado para controle de computador), carregado através de `llama-cpp-python`, que:

- Captura screenshots da tela.
- Gera comandos estruturados em JSON (ex.: `click`, `type`).
- Executa ações reais no desktop usando `xdotool`.
- Expõe uma **interface web** simples para enviar comandos em linguagem natural.

O objetivo é servir como **base de estudo e prototipagem** para agentes mais avançados de automação de desktop.

---

## ✨ Funcionalidades Atuais

- 🧠 **Execução local do Fara‑7B (GGUF)**  
  Carrega o modelo quantizado `Fara-7B-Q8_0.gguf` usando `llama-cpp-python`, com suporte opcional a GPU.

- 🖥️ **Interface Web (FastAPI + HTML/JS)**  
  Página em `http://localhost:8000` com:
  - Campo de texto para comandos em linguagem natural.
  - Botão “Executar Comando”.
  - Exibição da resposta bruta do modelo (JSON ou texto).
  - Exibição da última captura de tela.

- 📸 **Captura de Tela Automática**  
  Usa `scrot` para gerar `screenshots/latest.png` a cada requisição ao agente.

- 🖱️ **Execução de Ações no Desktop**  
  - `click`: Move o mouse e clica na coordenada retornada pelo modelo.
  - `type`: Digita um texto arbitrário no foco atual.  
  Implementado via `xdotool`.

- 🧪 **Scripts auxiliares**  
  - `fara_agent_simple.py`: loop de teste em linha de comando (sem web).
  - `fara_agent_pro.py`: versão principal com API + UI.
  - `test_fara.py`: base para testes de inferência.

---

## 🚀 Possíveis Extensões Futuras

Algumas ideias de evolução que podem ser implementadas por próximos colaboradores:

- 🔁 **Sequência de múltiplas ações**  
  Em vez de só uma ação por requisição, permitir que o modelo retorne uma lista ordenada de passos (workflow).

- 🌐 **Integração com Playwright / Selenium**  
  Rodar o agente diretamente dentro de um navegador controlado (sem depender apenas do desktop principal).

- 🧩 **Suporte a ferramentas adicionais**  
  - Abrir/fechar janelas específicas.
  - Operar apenas dentro de uma região da tela (ex.: uma VM ou container gráfico).
  - Controle de rolagem fino (`scroll` com delta).

- 🔐 **Autenticação na API**  
  - Token de acesso (Bearer) para proteger `/agent`.
  - Rate limiting básico para evitar abuso.

- 📜 **Histórico e logging estruturado**  
  - Persistir comandos, respostas JSON e screenshots associadas.
  - Interface web para navegação no histórico.

- 📦 **Containerização com Docker**  
  - Dockerfile para isolar dependências.
  - Possível uso em servidores remotos com acesso VNC.

---

## 🧱 Arquitetura e Estrutura de Pastas

fara-7b-local/
├── fara-env/ # Ambiente virtual Python (não versionado)
├── fara-model/ # Arquivos de modelo Fara-7B (.gguf, não versionados)
├── screenshots/ # Screenshots geradas em runtime
├── fara_agent_pro.py # ⭐ Agente principal (FastAPI + UI + ações)
├── fara_agent_simple.py # Versão minimalista (CLI)
├── fara_agent_real.py # Versão intermediária (histórico)
├── fara_agent.py # Protótipo inicial
├── test_fara.py # Código de teste
├── DESENVOLVIMENTO.md # Relatório técnico detalhado
├── README.md # Este arquivo
├── .gitignore # Ignora env, modelos e artefatos
└── LICENSE # MIT

text

---

## ⚙️ Requisitos

- **SO**: Linux (desenvolvido e testado no Linux Mint 22).
- **Python**: 3.12 (recomendado).
- **Hardware**:
  - CPU x86_64.
  - Opcional: GPU NVIDIA com ~4 GB (para `n_gpu_layers`).
- **Ferramentas de sistema**:
  - `xdotool`
  - `scrot`

---

## 🧰 Instalação e Setup

### 1. Clonar o repositório

git clone git@github.com:helciocosta/fara7b-agent-pro.git
cd fara7b-agent-pro

text

### 2. Criar ambiente virtual

python3.12 -m venv fara-env
source fara-env/bin/activate
pip install --upgrade pip

text

### 3. Instalar dependências Python

pip install llama-cpp-python fastapi uvicorn python-multipart pillow opencv-python

text

### 4. Instalar dependências de sistema

sudo apt update
sudo apt install xdotool scrot

text

### 5. Baixar o modelo Fara‑7B (GGUF)

Crie a pasta de modelos e coloque o arquivo `.gguf` nela:

mkdir -p fara-model
copie/baixe o arquivo Fara-7B-Q8_0.gguf para fara-model/

text

O código espera, por padrão:

model_path='./fara-model/Fara-7B-Q8_0.gguf'

text

---

## ▶️ Execução

Com o ambiente ativado (`source fara-env/bin/activate`) e o modelo na pasta correta:

python fara_agent_pro.py

text

Saída esperada no terminal:

Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)

text

Abra o navegador em:

- http://localhost:8000

---

## 💻 Uso pela Interface Web

Na página principal:

1. Digite um comando no campo de texto, por exemplo:
   - `abra o Firefox`
   - `digite meu nome na caixa de texto`
   - `clique na calculadora`

2. Clique em **“Executar Comando”**.

O que acontece internamente:

1. O backend captura uma screenshot com `scrot` e salva em `screenshots/latest.png`.
2. Monta um *prompt* para o Fara‑7B, incluindo o comando em linguagem natural e o formato JSON esperado.
3. O modelo gera uma (ou mais) ações em JSON.
4. O backend extrai a **primeira** linha que parece JSON, faz `json.loads` e monta um dicionário Python.
5. Dependendo do campo `"action"`:
   - `click`: chama `xdotool mousemove x y click 1`
   - `type`: chama `xdotool type "texto"`
6. A página mostra:
   - A resposta bruta do modelo.
   - As ações que foram interpretadas/executadas.
   - A última screenshot (depois da captura).

---

## 🧪 Uso pela linha de comando (modo simples)

Para testes sem interface web:

python fara_agent_simple.py

text

Exemplo de interação:

📝 Comando (ou 'sair'): click on calculator

🤖 Resposta:
{"action": "left_click", "coordinates": }

text

Esse script não executa a ação, apenas mostra o JSON gerado — útil para depuração e ajuste de prompts.

---

## 🛡️ Limitações e Cuidados

- O agente pode **clicar e digitar em qualquer lugar da tela**, então é recomendável:
  - Usar em um usuário/sessão isolada.
  - Evitar rodar enquanto trabalha em algo sensível.
- O modelo ainda pode:
  - Gerar JSON inválido ou múltiplos JSONs.
  - Confundir elementos visuais parecidos.
- O parsing atual considera **apenas a primeira linha** da resposta como JSON; futuras melhorias podem suportar listas de ações.

---

## 🧭 Roadmap Sugerido

Algumas ideias para quem quiser continuar o desenvolvimento:

- **Melhorar o parsing de ações**  
  - Suportar listas: `[{...}, {...}, ...]`.  
  - Validar esquema de JSON com `pydantic`.

- **Adicionar modos de segurança**  
  - “Dry-run”: apenas mostra o que faria, sem rodar `xdotool`.
  - Whitelist de aplicações/janelas permitidas.

- **Logs estruturados**  
  - JSON Lines (`.jsonl`) com `{timestamp, command, model_output, actions}`.
  - Ferramenta de visualização do histórico.

- **Configuração externa**  
  - Arquivo `config.yaml` com:
    - Caminho do modelo.
    - Parâmetros (`n_ctx`, `n_gpu_layers`, temperatura).
    - Mapeamento de teclas especiais.

- **Suporte a outros modelos GGUF**  
  - Tornar o carregamento do modelo mais genérico (ex.: variável de ambiente `MODEL_PATH`).

---

## 🤝 Contribuição

Contribuições são bem‑vindas!

Sugestão de fluxo:

1. Abra uma **issue** descrevendo a ideia ou bug.
2. Crie um branch:

git checkout -b feature/minha-feature

text
3. Implemente, atualize o `DESENVOLVIMENTO.md` se necessário.
4. Rode testes manuais (principalmente `fara_agent_pro.py`).
5. Envie um Pull Request com uma descrição clara.

---

## 📄 Licença

Este projeto é distribuído sob a **MIT License**.  
Isso permite uso, modificação e redistribuição (incluindo comercial), desde que sejam preservados os avisos de copyright e o texto da licença.

---

## 👤 Autor

**Helcio O Costa**  
Web Designer & Desenvolvedor Full Stack  
Brasil  

Se você usar este projeto como base para algo legal, considere mencionar o autor nos créditos do seu produto ou documentação.
