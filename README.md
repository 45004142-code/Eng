# Natural Language-Based Movie Retrieval

A project that allows users to find movies by entering keywords or natural language descriptions of their plots.

## Corpus
- **Source:** [Wikipedia Movie Plots](https://huggingface.co/datasets/Coder-Dragon/wikipedia-movies)
- **Size:** 30,671 documents (after removing documents with empty plots)

  The dataset contains information about movies, including their release year, title, director, genre, and plot summaries.

- **Why I chose it:**

  I've recently been enjoying watching movies, so I thought a project related to movies would be interesting to work on. I also liked the idea of discovering new movies that are similar to my favorite films through semantic search, based on their plot summaries.

## Setup

1. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Load the corpus**

   ```bash
   python load_corpus.py
   ```

   The script loads the dataset from Hugging Face:

   ```python
   from datasets import load_dataset

   ds = load_dataset("Coder-Dragon/wikipedia-movies", split="train")
   ```

   It removes documents with empty plots and calculates the number of documents, total tokens, and average document length.

4. **Run the TF-IDF baseline search**

   ```bash
   python baseline_search.py "<Query>"
   ```

   The script uses TF-IDF vectorization and cosine similarity to retrieve the most relevant movie plots.

   **Example Search Results**

   > **Query:** `A girl sings a song`

   | Rank | Movie | Score |
   | :---: | :--- | :---: |
   | 1 | Cadet Girl | 0.379 |
   | 2 | The Breakup Playlist | 0.208 |
   | 3 | Nice Girl? | 0.207 |

5. **Run the local LLM**

   First, install and download the model using Ollama:

   ```bash
   ollama pull qwen2.5:1.5b
   ```

   Then run:

   ```bash
   python llm_check.py
   ```

## Week 1 Progress
During Week 1, I set up my GitHub repository, prepared the Wikipedia Movie Plots corpus, implemented a simple TF-IDF search baseline, and installed Ollama to run a local LLM. I chose this topic because I have recently become more interested in watching movies, and I thought it would be interesting to discover new films similar to my favorite ones through semantic search. While testing the baseline, I noticed that finding good search queries was not always easy. In particular, TF-IDF sometimes returned irrelevant movies when the query contained words that also appeared in the plots but were used in a different context. This showed me that keyword-based search has limitations when it comes to understanding the actual meaning of a query.

## Week 2 Progress
During Week 2, I tested a sentiment analysis pipeline using DistilBERT and implemented a zero-shot classification pipeline to enrich the movie plot corpus with genre predictions. One interesting finding was that the model correctly identified "crime" and "drama" for `Requiem for a Handsome Bastard`, but failed to identify animation as the genre of `Lady and the Tramp`. One issue I encountered was the large number of inconsistent genre labels in the original dataset. It contained 2,038 unique genre labels, including variations such as "sci-fi" and "science fiction", as well as combinations of multiple genres. This made it difficult to use the original labels directly as candidate labels for zero-shot classification and to compare the model's predictions with the original metadata.

## Week 3

### How the LLM enrichment works
The LLM enrichment uses the `qwen2.5:1.5b` model locally through Ollama to classify movie plots into one to three genres. The current prompt version is **Prompt V2**, which includes worked examples to improve classification. The model runs with a temperature of `0.0` to ensure deterministic outputs. On a sample of `100` documents, Prompt V2 achieved an agreement rate of `58%` with the zero-shot pipeline, compared to `55%` with Prompt V1.

---

## Week 3 Progress
This week, I implemented an LLM-based genre classification function using `qwen2.5:1.5b` through Ollama and compared its predictions with the zero-shot pipeline on `100` movie plots. I also improved the prompt by adding worked examples in **Prompt V2**. The agreement rate increased from `55%` with Prompt V1 to `58%` with Prompt V2. One roadblock was that the model sometimes returned an empty genre list, which failed the output validation and required retries. The results showed that worked examples could correct some targeted errors, but their overall impact remained limited.