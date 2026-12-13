# NLP Practical — 8 Experiments

All code extracted from `NLP_Final_Exam_Guide_Hindi.pdf`
(NLP practical exam — final combined coding and viva guide).

Each experiment is one runnable Python file, experiment-wise,
including the Hindi example from the guide where the guide has one.

| # | Experiment | File |
|---|------------|------|
| 01 | Text preprocessing | `experiment-01-text-preprocessing.py` |
| 02 | N-gram language model | `experiment-02-ngram-language-model.py` |
| 03 | POS tagging and NER | `experiment-03-pos-tagging-ner.py` |
| 04 | Naive Bayes classification | `experiment-04-naive-bayes-classification.py` |
| 05 | Dictionary-based sentiment | `experiment-05-dictionary-based-sentiment.py` |
| 06 | Word2Vec embeddings | `experiment-06-word2vec-embeddings.py` |
| 07 | Transformer models | `experiment-07-transformer-models.py` |
| 08 | LSTM next-word prediction | `experiment-08-lstm-next-word-prediction.py` |

Extra: `wordnet-quick-reference.py` — the WordNet reference code
from the end of the guide.

## Setup

```bash
pip install -r requirements.txt
python -m nltk.downloader wordnet sentiwordnet vader_lexicon
python -m spacy download en_core_web_sm   # only for Experiment 03 (spaCy alternative)
```

## Run

```bash
python experiment-01-text-preprocessing.py
python experiment-02-ngram-language-model.py
# ... and so on, one file per experiment
```

## Notes

- Experiments 01, 02 (main code), 03 (dictionary version), 04 and 05
  (main code) need only the libraries listed in each file's header.
- Experiment 07 needs the transformer model weights — cached weights
  or internet on first run. Model downloads may be blocked in the lab.
- The guide notes its code was syntax-checked but external libraries
  and model inference were not fully execution-tested.
