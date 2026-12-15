# Dataset Card: Wikipedia Movie Plots

## Description
This project uses the `Coder-Dragon/wikipedia-movies` dataset, which contains movie information and plot summaries collected from Wikipedia. It covers films released between 1901 and 2020, across different genres and countries of origin. The dataset is used to develop a natural language-based movie retrieval system that allows users to search for films using plot descriptions.

## Source & Licensing
- **Source:** [Coder-Dragon/wikipedia-movies](https://huggingface.co/datasets/Coder-Dragon/wikipedia-movies)
- **Original content source:** Wikipedia
- **License:** Apache-2.0

The dataset is publicly available on Hugging Face under the Apache-2.0 license. This project uses it for educational and research purposes. The original source of the plot summaries is Wikipedia.

## Structure
The dataset contains the following fields:

| Field | Description |
| :--- | :--- |
| `Release Year` | Year the movie was released. |
| `Title` | Movie title. |
| `Origin/Ethnicity` | Country or cultural origin associated with the movie. |
| `Director` | Movie director(s). |
| `Cast` | Main cast members. |
| `Genre` | Movie genre or genre description. |
| `Wiki Page` | URL of the corresponding Wikipedia page. |
| `Plot` | Textual summary of the movie's plot. |
| `Image` | URL of an associated image, when available. |

The `Plot` field is used as documents in this project because the main goal is to retrieve movies based on natural-language descriptions of their stories.

## Size & Statistics
After filtering out empty or invalid plot descriptions, the corpus contains:

- **Documents:** 30,671
- **Total tokens:** 11,695,957
- **Average document length:** 381 tokens

Token counts are calculated using Python's `str.split()` method, so they represent whitespace-separated words rather than model-specific tokenizer tokens.

## Collection & Processing
The dataset is based on movie information and plot summaries from Wikipedia. However, the dataset card does not provide detailed information about the original data collection process.

For this project, I used the `train` split and applied the following preprocessing steps:

1. Loaded the dataset using the Hugging Face `datasets` library.
2. Identified the `Plot` column.
3. Removed entries with missing, non-string, or empty plot descriptions.
4. Used the remaining plot summaries as the document collection for information retrieval.

For the genre classification experiment, I also selected a random sample of 100 movies and applied a zero-shot classification model to their plot descriptions.

## Limitations & Biases
The dataset has several limitations that should be considered:

1. **Geographical bias**  
   American films tend to dominate many movie datasets, which may result in limited representation of films from other countries and regions.

2. **Incomplete metadata**  
   Some entries have missing information, such as directors, cast members, or genre labels.

3. **Noisy genre labels**  
   The `Genre` field contains inconsistent and highly varied labels. For example, genres may appear as `"sci-fi"`, `"science fiction"`, `"romantic comedy"`, or combinations of multiple genres.

4. **Uneven plot descriptions**  
   Some plots are very short, while others are much longer and more detailed. This can affect retrieval results.

Initial experiments showed that keyword-based retrieval can return irrelevant results when words appear in different contexts. Similarly, the zero-shot genre classification experiment did not always identify the expected genre. For example, the model failed to identify `"animation"` as the genre of *Lady and the Tramp* and assigned very low confidence scores to its predictions for *Men in Black 3*.

In conclusion, these limitations should be taken into account when evaluating the retrieval system and interpreting its results.