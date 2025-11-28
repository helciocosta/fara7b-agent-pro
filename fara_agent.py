from llama_cpp import Llama

llm = Llama(
    model_path='./fara-model/Fara-7B-Q8_0.gguf',
    n_ctx=4096,
    n_gpu_layers=0,
    verbose=False,
    chat_format="chatml"
)

system_prompt = """Você é um agente de automação de computador. Suas ações devem ser em formato JSON.
Você pode realizar as seguintes ações:
- click(x, y): clicar em coordenadas x,y
- type(text): digitar texto
- screenshot(): tirar captura de tela
- key(key_name): pressionar tecla (ex: "enter", "tab", "ctrl+c")

Sempre responda com ações JSON estruturadas."""

while True:
    task = input("\nComando (ou 'sair'): ")
    if task.lower() == 'sair': 
        break
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": task}
    ]
    
    response = llm.create_chat_completion(
        messages=messages,
        temperature=0.1,
        max_tokens=300
    )
    
    print(response['choices'][0]['message']['content'])
