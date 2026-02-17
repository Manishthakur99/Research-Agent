from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Choose a small local model to test (MPT-7B-Instruct or smaller)
MODEL_NAME = "mosaicml/mpt-7b-instruct"  

print("Loading model... (this may take a while)")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,  # use float16 for less memory
    device_map="auto"            # automatically uses GPU if available
)
print("Model loaded successfully!")

def generate_answer(prompt: str, max_tokens: int = 200):
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    output = model.generate(**inputs, max_new_tokens=max_tokens)
    answer = tokenizer.decode(output[0], skip_special_tokens=True)
    return answer
