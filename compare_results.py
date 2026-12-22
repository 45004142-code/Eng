
import ast
import pandas as pd

from llm_enrich import llm_classify


INPUT_PATH = "results/enriched_movies_v2.csv"
OUTPUT_PATH = "results/llm_vs_pipeline_v2.csv"


def parse_genres(value):
    """
    Convert a pipeline prediction into a normalized list of genres.
    """
    if isinstance(value, list):
        genres = value

    elif pd.isna(value):
        genres = []

    else:
        value = str(value).strip()

        try:
            genres = ast.literal_eval(value)

            if not isinstance(genres, list):
                genres = [genres]

        except (ValueError, SyntaxError):
            genres = [
                genre.strip()
                for genre in value.split(",")
                if genre.strip()
            ]

    return sorted(set(str(g).strip().lower() for g in genres))


def main():

    df = pd.read_csv(INPUT_PATH)

    results = []

    for i, row in df.iterrows():

        plot = row["Plot"]
        title = row["Title"]

        # Week 2
        pipeline_genres = parse_genres(row["Predicted_Genres"])

        # Week 3-4
        llm_result = llm_classify(plot, prompt_version="v2")
        llm_genres = parse_genres(llm_result["genres"])

        # Compare the genre sets
        pipeline_set = set(pipeline_genres)
        llm_set = set(llm_genres)

        agree = len(pipeline_set & llm_set) > 0

        results.append({
            "doc_id": i,
            "title": title,
            "pipeline_prediction": pipeline_genres,
            "llm_prediction": llm_genres,
            "agree": agree
        })

        print(f"\n{i + 1}/{len(df)}: {title}")
        print("Pipeline:", pipeline_genres)
        print("LLM:", llm_genres)
        print("Agree:", agree)

    results_df = pd.DataFrame(results)

    results_df.to_csv(OUTPUT_PATH, index=False)

    agreement_rate = results_df["agree"].mean() * 100

    print("\n===== Comparison Results =====")
    print(f"Total documents: {len(results_df)}")
    print(f"Agreement rate: {agreement_rate:.2f}%")
    print(f"Saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
