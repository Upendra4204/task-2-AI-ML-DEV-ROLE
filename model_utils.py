from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

class RecipeGenerator:
    def __init__(self, model_name: str = "models/distilgpt2", device: str = None):
        self.model_name = model_name
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
        self.model.to(self.device)

    def generate(self, ingredients: list, max_length: int = 200, temperature: float = 0.8):
        prompt = self._build_prompt(ingredients)
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        outputs = self.model.generate(
            **inputs,
            max_length=max_length,
            do_sample=True,
            temperature=temperature,
            top_p=0.95,
            pad_token_id=self.tokenizer.eos_token_id
        )
        text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return text[len(prompt):].strip()

    def _build_prompt(self, ingredients: list):
        ingr_str = ", ".join(ingredients)
        prompt = (
            f"You are a helpful cooking assistant. Given the available ingredients: {ingr_str}.\n"
            "Provide a simple recipe with a title, ingredients list, and step-by-step instructions.\n\nRecipe:\n"
        )
        return prompt
