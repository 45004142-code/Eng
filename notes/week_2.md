## Step 1 - Subword Tokenization

### A. Which of your corpus words got split into pieces, and why do you think so?
The word `"stereotypically"` was split into three subword tokens (`stereo` + `##typical` + `##ly`). This is because WordPiece tokenization breaks words into smaller units when the whole word is not represented as a single token in the vocabulary.

### B. Explain why the number of tokens is higher than the number of words.
There are two reasons for this phenomenon:
1. Punctuation marks such as `.` and `,` are also counted as separate tokens.
2. Words like `"stereotypically"` are split into multiple subword tokens instead of one.

As a result, the total number of tokens is higher than the number of words.

### C. Why do you have a different number of tokens to the number of ids?
The number of IDs is two higher than the number of tokens because the tokenizer adds two special tokens: `[CLS]` at the beginning and `[SEP]` at the end of the sentence.

---

## Step 2 - Test first pipeline

### Role of the `truncation` parameter
The `truncation` parameter controls whether input sequences that exceed the maximum length accepted by a model are shortened or not. In our project, we should include `truncation=True` because movie plot descriptions can vary in length, and some may exceed the model's maximum input length. This helps prevent errors caused by excessively long inputs and ensures that the model receives sequences within its supported length.

---

## Step 3 - Enrich corpus

### What did the model get right?
The model correctly identified several genres. For example, it predicted `"crime"` and `"drama"` for *Requiem for a Handsome Bastard*, which matches its original genre (crime drama). It also identified `"war"` as the top genre for *The Wind Cannot Read*.

### Mistakes
Some predictions were inaccurate. For example, for *Lady and the Tramp*, the model predicted `"fantasy"` and `"science fiction"` instead of `"animation"`. For *Men in Black 3*, it ranked `"science fiction"` first, but the confidence score was very low (`0.035`). This suggests that the model does not always identify the correct genre.

### Zero-Shot: Changing a candidate label
I changed the candidate label from `"science fiction"` to `"science fiction film"` and compared the results using the same movie plot (*Men in Black 3*). The score slightly decreased from `0.035` to `0.032`, while the other predictions remained unchanged.

---

## Step 4 - Read the model card

### Who uploaded it, and what base model was it built from?
The model was uploaded by `valhalla`. It is based on `facebook/bart-large-mnli` and uses the **No Teacher Distillation** technique. Alternating layers were copied from the original model and further fine-tuned on the same data.

### What data was it fine-tuned on? Is that data similar to your corpus?
The model was fine-tuned on the **MNLI (Multi-Genre Natural Language Inference)** dataset. This dataset is not very similar to our movie plot corpus because it focuses on natural language inference rather than movie descriptions.

### What is its license? Could you ship it in a commercial product?
The model card does not specify a license. Because no clear license is provided, we cannot safely ship it in a commercial product without further verification or permission from the author.

### One limitation the card mentions, or, if the card is incomplete, say so: "the card does not document X".
The model has slightly lower accuracy than the original `bart-large-mnli`. Its matched accuracy is `87.08%`, compared to `89.9%` for the original model, showing a small performance reduction after distillation.