
import random
import os
import pandas as pd
from transformers import pipeline
from load_corpus import documents, ds


# 1. Load the zero-shot classification model
classifier = pipeline(
    "zero-shot-classification",
    model="valhalla/distilbart-mnli-12-1"
)

candidate_labels = [
    "drama",
    "comedy",
    "horror",
    "action",
    "thriller",
    "western",
    "romance",
    "adventure",
    "crime",
    "musical",
    "science fiction",
    "mystery",
    "war",
    "animation",
    "fantasy"
]


# 2. Define the enrichment function
def enrich_plot(plot):
    result = classifier(
        plot,
        candidate_labels,
        multi_label=True
    )

    return {
        "predicted_genres": result["labels"],
        "genre_scores": result["scores"]
    }

# 3. Run the pipeline over a sample
def main():
    random.seed(42)

    sample_size = 100
    sample_indices = random.sample(
        range(len(documents)),
        sample_size
    )

    sampled_documents = [documents[i] for i in sample_indices]
    sampled_ds = ds.select(sample_indices)

    print(f"Number of candidate labels: {len(candidate_labels)}")

    results = []

    for index, plot in enumerate(sampled_documents):

        prediction = enrich_plot(plot)
        movie = sampled_ds[index]

        results.append({
            "Title": movie["Title"],
            "Plot": plot,
            "Original_Genre": movie["Genre"],
            "Predicted_Genres": ", ".join(prediction["predicted_genres"]),
            "Genre_Scores": ", ".join(
                f"{score:.3f}" for score in prediction["genre_scores"]
            )
        })

        if (index + 1) % 10 == 0:
            print(f"Processed {index + 1}/{sample_size} movies")

    test_plot = df.loc[
    df["Title"] == "Men in Black 3", "Plot"
].iloc[0]

original_labels = candidate_labels.copy()

    # 4. Save the results as CSV
    os.makedirs("results", exist_ok=True)

    df = pd.DataFrame(results)

    df.to_csv(
        "results/enriched_movies.csv",
        index=False
    )

    print("Enriched corpus saved successfully!")


if __name__ == "__main__":
    main()
