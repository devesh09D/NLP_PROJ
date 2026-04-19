import torch
from datasets import load_dataset
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification, 
    TrainingArguments, 
    Trainer
)

print("Step 2: Loading dataset...")
# Load a subset of the dataset so training completes in a reasonable time for testing
dataset = load_dataset("deepset/prompt-injections", split="train[:2000]")

# The dataset usually has 'text' and 'label' columns (0 for safe, 1 for injection)
# We will split it into train and validation
dataset = dataset.train_test_split(test_size=0.2)

model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)

def tokenize_function(examples):
    return tokenizer(examples["text"], padding="max_length", truncation=True, max_length=128)

print("Step 3: Tokenizing dataset...")
tokenized_datasets = dataset.map(tokenize_function, batched=True)

model = AutoModelForSequenceClassification.from_pretrained(
    model_name, 
    num_labels=2,
    id2label={0: "SAFE", 1: "MALICIOUS"},
    label2id={"SAFE": 0, "MALICIOUS": 1}
)

training_args = TrainingArguments(
    output_dir="./firewall_model",
    eval_strategy="epoch",
    save_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    num_train_epochs=1, # Just 1 epoch to keep it fast
    weight_decay=0.01,
    logging_steps=10
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_datasets["train"],
    eval_dataset=tokenized_datasets["test"],
)

print("Training the Interceptor...")
trainer.train()

print("Saving the Firewall...")
trainer.save_model("./firewall_model")
tokenizer.save_pretrained("./firewall_model")
print("✅ Done! The DeBERTa firewall is now fine-tuned and saved in ./firewall_model")
