import ollama

model = "qwen2.5:1.5b"

prompt = """
Imagine a science-fiction movie about a person who discovers
that their memories have been artificially created.
Describe the story in a few sentences.
"""

def generate_outputs(experiment_name, temperature, seed=None):
    print(f"\n===== {experiment_name} =====")

    for i in range(3):
        options = {
                "temperature": temperature,
                "num_predict": 60
                }

        if seed is not None:
            options["seed"] = seed

        response = ollama.chat(
                model=model,
                messages=[
                    {"role": "user", "content": prompt}
                    ],
                options=options
            )

        output = response["message"]["content"]

        print(f"\nRun {i + 1}:")
        print(output)

# Experiment A: Temperature 0
generate_outputs(
    experiment_name="Temperature 0",
    temperature=0
)

# Experiment B: Temperature 1.0
generate_outputs(
    experiment_name="Temperature 1.0",
    temperature=1.0
)

# Experiment C: Temperature 1.0 + fixed seed
generate_outputs(
    experiment_name="Temperature 1.0 + Seed 42",
    temperature=1.0,
    seed=42
)

