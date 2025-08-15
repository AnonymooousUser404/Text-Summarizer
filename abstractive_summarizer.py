from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "models/bart-large-cnn"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def abstractive_summarize(text, min_length, max_length):
    inputs = tokenizer(text,return_tensors="pt", max_length=1024, truncation=True, padding=True)
    summary_ids = model.generate(
        inputs["input_ids"],
        max_length=max_length,
        min_length=min_length,
        length_penalty=1.2,
        num_beams=4,
        early_stopping=True,
        no_repeat_ngram_size=3  # Prevents 3-word repeats
    )
    return tokenizer.decode(summary_ids[0], skip_special_tokens=True)
