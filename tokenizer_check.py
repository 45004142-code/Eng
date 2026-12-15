from transformers import AutoTokenizer

# Load the tokenizer 
tokenizer = AutoTokenizer.from_pretrained(
    "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

sentences = (
    "A bartender is working at a saloon, serving drinks to customers. "
    "After he fills a stereotypically Irish man's bucket with beer, Carrie Nation and her followers burst inside. "
)

# Count words 
words = sentences.split()

# Tokenization
tokens = tokenizer.tokenize(sentences)

# Convert tokens into IDs
ids = tokenizer.encode(sentences)

# Display results
print(f"{len(words)} words -> {len(tokens)} tokens: {tokens}")
print(f"ids: {ids}")
print(f"Vocabulary size: {tokenizer.vocab_size}")