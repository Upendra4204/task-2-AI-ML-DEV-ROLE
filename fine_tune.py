from datasets import Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments, DataCollatorForLanguageModeling
import json

MODEL = "distilgpt2"
TOKENIZER = AutoTokenizer.from_pretrained(MODEL)

def load_recipes(path="data/recipes.json"):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    texts = []
    for r in data:
        txt = f"Recipe Title: {r['title']}\nIngredients: {', '.join(r['ingredients'])}\nSteps: {' '.join(r['steps'])}\n"
        texts.append({"text": txt})
    return texts

if __name__ == '__main__':
    texts = load_recipes()
    ds = Dataset.from_list(texts)
    def tokenize(x):
        return TOKENIZER(x['text'], truncation=True, max_length=512)
    tokenized = ds.map(tokenize, batched=True, remove_columns=['text'])
    model = AutoModelForCausalLM.from_pretrained(MODEL)
    data_collator = DataCollatorForLanguageModeling(tokenizer=TOKENIZER, mlm=False)
    args = TrainingArguments(
        output_dir='ft-output',
        per_device_train_batch_size=2,
        num_train_epochs=3,
        save_total_limit=1,
        logging_steps=10
    )
    trainer = Trainer(model=model, args=args, train_dataset=tokenized, data_collator=data_collator)
    trainer.train()
    trainer.save_model('ft-output')
