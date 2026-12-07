from datasets import load_dataset

# Load the original dataset
ds = load_dataset("Coder-Dragon/wikipedia-movies", split="train")

# Find the column containing movie plots
plot_column = next(
    (col for col in ds.column_names if col.lower() == "plot"),
    None
)

if plot_column is None:
    raise ValueError(
        f"No Plot column found. Available columns: {ds.column_names}"
    )

# Remove documents with empty plots
ds = ds.filter(
    lambda example: isinstance(example[plot_column], str)
    and len(example[plot_column].strip()) > 0
)

# Extract movie plots into a list 
documents = ds[plot_column]

# Statistics
num_documents = len(documents)

num_tokens = sum(
    len(document.split())
    for document in documents
)

average_length = (
    num_tokens / num_documents
    if num_documents > 0
    else 0
)

print(f"Loaded {num_documents} documents")

print(
    f"{num_documents} documents, "
    f"{num_tokens} tokens, "
    f"{average_length:.0f} tokens/doc on average"
)