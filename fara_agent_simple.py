from llama_cpp import Llama
import json
import time

llm = Llama(
    model_path='./fara-model/Fara-7B-Q8_0.gguf',
    n_ctx=2048,
    n_gpu_layers=20,
    verbose=False
)

print("=== Fara-7B Agent Simples ===\n")

while True:
    task = input("📝 Comando (ou 'sair'): ").strip()
    if task.lower() == 'sair':
        break
    
    print("\n⏳ Processando...")
    
    # Prompt simples e direto
    prompt = f"Task: {task}\nRespond with ONLY a valid JSON action object with keys: action, coordinates (x,y), and text if needed."
    
    response = llm(
        prompt,
        max_tokens=150,
        temperature=0.3,  # Aumentado para menos repetição
        top_p=0.9,
        repeat_penalty=1.1
    )
    
    result = response['choices'][0]['text'].strip()
    print(f"\n🤖 Resposta:\n{result}\n")
