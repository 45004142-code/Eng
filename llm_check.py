import ollama

response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": "Explain TF-IDF in two sentences."}],
)
print(response["message"]["content"])

# Time capsule question
question = """
According to the plot of Kansas Saloon Smashers (1901),
who enters the saloon, what do they do there,
and what happens to the bartender?
"""

time_capsule = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": question}
    ],
)

answer = time_capsule["message"]["content"]

print("\nTime Capsule Question:")
print(question)

print("\nTime Capsule Answer:")
print(answer)