
import json
import sys
import ollama

from prompts import PROMPT_V1, CANDIDATE_GENRES, PROMPT_V2

GENRE_ALIASES = {
    "sci-fi": "science fiction",
    "scifi": "science fiction",
    "romantic": "romance",
}

MODEL = "qwen2.5:1.5b"
TEMPERATURE = 0



def llm_classify(text: str, prompt_version="v1", retries: int = 2) -> dict:
    """
    Classify a movie plot into one to three genres using a local LLM.

    The function uses the Qwen2.5:1.5b model through Ollama with a
    temperature of 0. It selects a prompt version (V1 or V2) and asks
    the model to return a JSON object containing a list of genres.
    The output must contain between one and three genres, using only
    labels from the predefined candidate genre list or "unknown".
    The function makes one initial attempt and retries invalid outputs
    up to the specified number of additional attempts. If all attempts
    fail, it returns {"genres": ["unknown"]}.

    Args:
        text (str): The movie plot to classify.
        prompt_version (str): The prompt version to use, either "v1"
            or "v2". Defaults to "v1".
        retries (int): The number of additional attempts after the
            initial call. Defaults to 2.

    Returns:
        dict: A dictionary containing the predicted genres, for example
            {"genres": ["drama", "romance"]}. If classification fails,
            the function returns {"genres": ["unknown"]}.

    Known limitations:
        The model may misclassify ambiguous plots or fail to identify
        relevant genres. Adding worked examples in Prompt V2 produced
        only a small increase in agreement with the zero-shot pipeline
        (from 55% to 58%), and some targeted errors remained unresolved.
        The evaluation also used examples from the same documents,
        which may introduce evaluation contamination.
    """

    if prompt_version == "v1":
        prompt_template = PROMPT_V1
    elif prompt_version == "v2":
        prompt_template = PROMPT_V2
    else:
        raise ValueError(f"Invalid prompt version: {prompt_version}")

    prompt = prompt_template.format(text=text)

    for attempt in range(retries + 1):
        try:
            response = ollama.chat(
                model=MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                format="json",
                options={"temperature": TEMPERATURE}
            )

            output = response["message"]["content"]
            result = json.loads(output)

            genres = result.get("genres")

            if not isinstance(genres, list):
                raise ValueError("Genres must be a list.")

            if not all(isinstance(g, str) for g in genres):
                raise ValueError("All genres must be strings.")

            genres = [
                GENRE_ALIASES.get(
                    genre.strip().lower(),
                    genre.strip().lower()
                )
                for genre in genres
            ]

            print("Predicted genres:", repr(genres))
            print("Candidate genres:", CANDIDATE_GENRES)

            if not 1 <= len(genres) <= 3:
                raise ValueError("Select between 1 and 3 genres.")

            if not all(
                genre in CANDIDATE_GENRES or genre == "unknown"
                for genre in genres
            ):
                raise ValueError("Invalid genre label.")

            if "unknown" in genres and len(genres) > 1:
                raise ValueError(
                    "'unknown' cannot be combined with other genres."
                )

            return {"genres": genres}

        except (json.JSONDecodeError, ValueError, KeyError) as error:
            print(f"Attempt {attempt + 1} failed: {error}")

        except Exception as error:
            print(f"Unexpected error: {error}")

    return {"genres": ["unknown"]}


if __name__ == "__main__":

    # Select prompt version from the command line.
    prompt_version = sys.argv[1] if len(sys.argv) > 1 else "v1"

    if prompt_version not in ["v1", "v2"]:
        raise ValueError("Use either 'v1' or 'v2'.")

    print(f"Using prompt version: {prompt_version}")

    test_plots = [
        """
        A young woman falls in love with a man, but their families
        oppose their relationship.
        """,

        """
        A group of astronauts discovers an unknown planet
        where strange creatures threaten their survival.
        """,

        "A man.",

        """
        This text is about how to bake a chocolate cake.
        """
    ]

    for i, plot in enumerate(test_plots, start=1):
        result = llm_classify(
            plot,
            prompt_version=prompt_version
        )

        print(f"\nTest {i}:")
        print(json.dumps(result, indent=2))
