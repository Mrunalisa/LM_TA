from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import json
# SMALL + RELIABLE MODEL
tokenizer = AutoTokenizer.from_pretrained("t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("t5-small")
faq_data = json.load(open("data/faq.json", "r"))
def answer_faq(question):
    # Check predefined FAQ first
    for item in faq_data:
        if item["question"].lower() in question.lower():
            return item["answer"]
    prompt = f"Answer this HR question: {question}"
    encoded = tokenizer(prompt, return_tensors="pt")
    output = model.generate(**encoded, max_length=60)
    return tokenizer.decode(output[0], skip_special_tokens=True)
