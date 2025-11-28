from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_name = "microsoft/fara-7b"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16)
model.eval()

inputs = tokenizer("Open the calculator app and add 2 plus 2.", return_tensors="pt")
outputs = model.generate(**inputs, max_new_tokens=50)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
