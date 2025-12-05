from datasets import Dataset
from transformers import T5Tokenizer, T5ForConditionalGeneration, DataCollatorForSeq2Seq, Trainer, TrainingArguments
import os
MODEL_ID = os.getenv("MODEL_ID","google/flan-t5-base")
tokenizer = T5Tokenizer.from_pretrained(MODEL_ID)
model = T5ForConditionalGeneration.from_pretrained(MODEL_ID)
data = {
  "train":[{"src":"Los niño jugarón.","tgt":"Los niños jugaron."}]*50,
  "validation":[{"src":"Ellos fueron a su ksa.","tgt":"Ellos fueron a su casa."}]*10,
}
def gen(ds):
    for r in ds: yield {"input_text":"corregir: "+r["src"], "labels": r["tgt"]}
def tokenize(batch):
    inps = tokenizer(batch["input_text"], padding="max_length", truncation=True, max_length=128)
    with tokenizer.as_target_tokenizer():
        labels = tokenizer(batch["labels"], padding="max_length", truncation=True, max_length=128)
    inps["labels"] = labels["input_ids"]; return inps
train_ds = Dataset.from_generator(lambda: gen(data["train"]))
val_ds = Dataset.from_generator(lambda: gen(data["validation"]))
train_tok = train_ds.map(tokenize, batched=True, remove_columns=train_ds.column_names)
val_tok = val_ds.map(tokenize, batched=True, remove_columns=val_ds.column_names)
collator = DataCollatorForSeq2Seq(tokenizer, model=model)
args = TrainingArguments(output_dir="./ckpts", per_device_train_batch_size=8, per_device_eval_batch_size=8, num_train_epochs=1, learning_rate=5e-5, evaluation_strategy="epoch", save_strategy="epoch")
trainer = Trainer(model=model, args=args, train_dataset=train_tok, eval_dataset=val_tok, data_collator=collator)
trainer.train()
model.save_pretrained("./model_ft"); tokenizer.save_pretrained("./model_ft")
