from llama_cpp import Llama
from playwright.async_api import async_playwright
import asyncio
import json
import subprocess
import time

llm = Llama(
    model_path='./fara-model/Fara-7B-Q8_0.gguf',
    n_ctx=4096,
    n_gpu_layers=20,
    verbose=False
)

def take_screenshot():
    """Captura a tela usando screenshot-tool"""
    result = subprocess.run(['gnome-screenshot', '-f', '/tmp/screenshot.png'], capture_output=True)
    return '/tmp/screenshot.png'

def execute_action(action_json):
    """Executa ações baseadas no JSON do modelo"""
    try:
        action = json.loads(action_json)
        action_type = action.get('action', '').lower()
        
        if action_type == 'click':
            x, y = action.get('x', 0), action.get('y', 0)
            subprocess.run(['xdotool', 'mousemove', str(x), str(y), 'click', '1'])
            print(f"✓ Clicado em ({x}, {y})")
        
        elif action_type == 'type':
            text = action.get('text', '')
            subprocess.run(['xdotool', 'type', text])
            print(f"✓ Digitado: {text}")
        
        elif action_type == 'key':
            key = action.get('key', '')
            subprocess.run(['xdotool', 'key', key])
            print(f"✓ Tecla pressionada: {key}")
            
    except json.JSONDecodeError:
        print("⚠ Resposta não é JSON válido")

print("Fara-7B Agent iniciado! (Digite 'sair' para encerrar)")

while True:
    task = input("\n📝 Comando: ")
    if task.lower() == 'sair':
        print("Encerrando...")
        break
    
    # Tira screenshot
    screenshot_path = take_screenshot()
    print(f"📸 Screenshot capturado: {screenshot_path}")
    
    # Gera resposta do modelo
    prompt = f"Tarefa: {task}\nExecute as ações necessárias em formato JSON com 'action', 'x', 'y', 'text', ou 'key'."
    output = llm(prompt, max_tokens=300, temperature=0.1)
    
    print("\n🤖 Resposta do Fara-7B:")
    print(output['choices'][0]['text'])
    
    # Tenta executar ações
    execute_action(output['choices'][0]['text'])
    time.sleep(1)
