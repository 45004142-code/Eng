## Step 1 - Test the temperature

### What differs between the 3 blocks and why?
The three blocks showed different levels of variation in their outputs. At temperature `0.0`, the model produced generic descriptions such as `"a science-fiction movie"` or `"a character"`, whereas at temperature `1.0`, it generated more diverse expressions and story settings, such as `"the thrilling science-fiction movie"`. With temperature `1.0` and a fixed seed of `42`, all three outputs were identical, demonstrating the reproducibility of the generation process.

### Which setting will you use for your project’s task and why?
For my project, I will use temperature `0.0` or a low temperature because movie genre classification requires consistent and reliable predictions rather than creative variations.

---

## Step 3 - Compare results
- **Agreement rate:** `55%` (55/100 movies).
- **Disagreement analysis:** I compared five disagreement cases with the original genre labels in the corpus. The pipeline appeared more consistent with the original labels in four cases (*Leathernecking*, *Phillauri*, *Outland*, and *Uchū Senkan Yamato 2199: Hoshi-Meguru Hakobune*), while the LLM performed better for *Screaming Eagles*.
- **Systematic pattern:** The pipeline and the LLM often selected different genres. The pipeline sometimes predicted irrelevant genres, while the LLM occasionally captured a relevant genre that the pipeline missed. However, the comparison is somewhat limited by the wide variety of genre labels in the original corpus. The dataset contains combined labels like `"Musical comedy"` and `"Romance/comedy"`, as well as very specific ones like `"Science fiction anime"`, rather than using simple standardized genres.

---

## Step 4 - Improve LLM results

### Did agreement change?
The agreement rate increased from `55%` with Prompt V1 to `58%` with Prompt V2. This represents a slight improvement of `3` percentage points. The overall effect of adding worked examples was limited.

### Did the specific errors you targeted get fixed? Did anything get worse?
Among the three targeted examples, *Men in Black 3* was correctly classified by V2, which predicted `"science fiction"` and `"comedy"`. For *Leathernecking* and *Main Aurr Mrs Khanna*, the predictions changed partially, but the expected genres were not fully recovered.

I also observed that the disagreement lists differed between V1 and V2. Nine disagreements appeared only in V1, while seven appeared only in V2. This suggests that some predictions improved, while other disagreements emerged with the new prompt. Therefore, the worked examples had a limited and inconsistent effect.

### Your examples came from the same documents you evaluate on. Is that a problem?
Yes. This introduces **data leakage** because some evaluation documents were also included as examples in the prompt. While an increase in the agreement rate is therefore expected, the improvement was smaller than expected. Consequently, this result does not necessarily demonstrate that Prompt V2 generalizes better to unseen movie plots. A more reliable evaluation would draw worked examples from a separate training set and test the prompt only on unseen documents.