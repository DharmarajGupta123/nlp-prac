"""
Experiment 07 — Transformer Models
------------------------------------
BERT is encoder-only; BART is encoder-decoder for generation.
Pretrained inference is not fine-tuning.

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-07-transformer-models.py
Needs: transformers (+ torch). Requires cached weights or
       internet to download the models on first run.
"""

from transformers import pipeline

# --- BERT sentiment analysis ---
classifier = pipeline(
    "sentiment-analysis", model="textattack/bert-base-uncased-SST-2"
)
for text in ["I love this movie", "This movie is terrible"]:
    print(text, classifier(text))

# Expected result: positive / negative respectively.


# --- BERT question answering ---
qa = pipeline(
    "question-answering", model="deepset/bert-base-cased-squad2"
)
context = "BERT was introduced by Google in 2018."
result = qa(question="Who introduced BERT?", context=context)
print("Answer:", result["answer"])

# Expected answer: Google


# --- BART summarization ---
summarize = pipeline(
    "summarization", model="facebook/bart-large-cnn"
)
text = (
    "NLP helps computers process human language. "
    "It supports translation and sentiment analysis. "
    "Models can also answer questions from documents."
)
print(summarize(text, max_length=30, min_length=8, do_sample=False))

# Summarization wording varies.
# Do not confuse BERT classification/QA with BART generation.
# Model downloads may be blocked.
# For Hindi, a multilingual summarization-fine-tuned checkpoint
# is needed; base mT5 is not sufficient. No verified Hindi
# checkpoint is supplied in the guide.
