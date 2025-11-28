from llama_cpp import Llama
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image
import uvicorn
import json
import subprocess
import os
import time
import base64
from io import BytesIO

app = FastAPI(title="Fara-7B Agent PRO")

llm = Llama(
    model_path='./fara-model/Fara-7B-Q8_0.gguf',
    n_ctx=4096,
    n_gpu_layers=20,
    verbose=False
)

# Diretório para screenshots
os.makedirs("screenshots", exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def index():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Fara-7B Agent PRO</title>
    <style>
    body{font-family:Arial;padding:20px;max-width:800px;margin:auto;}
    input,textarea{width:100%;padding:10px;margin:10px 0;box-sizing:border-box;}
    button{background:#007cba;color:white;padding:12px 24px;border:none;cursor:pointer;font-size:16px;}
    #screenshot{max-width:100%;height:auto;border:1px solid #ddd;}
    .response{background:#f0f8ff;padding:15px;border-radius:5px;margin:10px 0;}
    </style>
    </head>
    <body>
    <h1>🚀 Fara-7B Agent PRO</h1>
    <textarea id="command" rows="3" placeholder="Digite um comando como: 'abra o Firefox e pesquise por Linux Mint'"></textarea>
    <br><button onclick="sendCommand()">Executar Comando</button>
    <div id="result"></div>
    <img id="screenshot" style="display:none;">
    <script>
    async function sendCommand(){
        const cmd = document.getElementById('command').value;
        const result = document.getElementById('result');
        result.innerHTML = '<p>⏳ Processando...</p>';
        
        const response = await fetch('/agent', {
            method: 'POST',
            headers: {'Content-Type': 'application/x-www-form-urlencoded'},
            body: 'command=' + encodeURIComponent(cmd)
        });
        
        const data = await response.json();
        result.innerHTML = `
            <div class="response">
                <h3>🤖 Resposta do Fara-7B:</h3>
                <pre>${data.response}</pre>
                <h3>✅ Ações Executadas:</h3>
                <pre>${JSON.stringify(data.actions, null, 2)}</pre>
            </div>
            <img id="screenshot" src="/screenshot" style="display:block;">
        `;
    }
    </script>
    </body>
    </html>
    """

@app.get("/screenshot")
async def get_screenshot():
    """Retorna a última screenshot"""
    if os.path.exists("screenshots/latest.png"):
        return FileResponse("screenshots/latest.png", media_type="image/png")
    return {"error": "No screenshot available"}

@app.post("/agent")
async def run_agent(command: str = Form(...)):
    """Executa comando do Fara-7B"""
    
    # 1. Captura screenshot
    subprocess.run(["scrot", "screenshots/latest.png"])
    
    # 2. Gera resposta do modelo
    prompt = f"""Tarefa: {command}

Analise a tela e responda APENAS com JSON válido:
{{
  "action": "click|type|key|scroll",
  "coordinates": [x, y],
  "text": "texto a digitar (opcional)",
  "description": "o que você fez"
}}"""
    
    response = llm(prompt, max_tokens=200, temperature=0.2)
    model_response = response['choices'][0]['text'].strip()
    
    # 3. Extrai e executa ações
    actions = []
    try:
        # pega só a primeira linha que pareça JSON
        first_line = model_response.splitlines()[0].strip()
        action_data = json.loads(first_line)
        actions.append(action_data)
        
        if action_data.get('action') == 'click':
            x, y = action_data['coordinates']
            subprocess.run(['xdotool', 'mousemove', str(x), str(y), 'click', '1'])
        elif action_data.get('action') == 'type':
            text = action_data.get('text', '')
            subprocess.run(['xdotool', 'type', text])
        
    except Exception:
        actions = [{"error": "JSON inválido", "raw": model_response}]
    
    return {
        "response": model_response,
        "actions": actions,
        "screenshot": True
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
