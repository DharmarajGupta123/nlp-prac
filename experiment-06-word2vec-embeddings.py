"""
Experiment 06 — Word2Vec Embeddings
-------------------------------------
CBOW predicts target from context; Skip-gram predicts
context from target. Cosine similarity compares vectors.

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-06-word2vec-embeddings.py
Needs: gensim (main code), nltk (WordNet alternative)
"""

from gensim.models import Word2Vec

sentences = [
    "king queen palace",
    "queen woman royal",
    "dog puppy animal",
    "king man royal",
    "dog cat animal",
    "cat kitten animal",
]
corpus = [s.split() for s in sentences]

# sg=1 selects Skip-gram (sg=0 would select CBOW)
model = Word2Vec(
    corpus, vector_size=10, window=2, min_count=1, sg=1, workers=1, seed=42, epochs=100
)

print(model.wv["king"])
print(model.wv.most_similar("king", topn=3))
print(model.wv.similarity("king", "queen"))

# Expected result: a 10-dimensional vector.
# Similarity values vary and are not reliable on tiny data.
# KeyError means the word is not in the vocabulary.
# WordNet is not an embedding model.


# --- Alternative implementation (WordNet similarity) ---
# from nltk.corpus import wordnet as wn
#
# word1 = wn.synset("dog.n.01")
# word2 = wn.synset("cat.n.01")
# print(word1.definition())
# print(word2.definition())
# print("Similarity:", word1.wup_similarity(word2))
# for syn in wn.synsets("happy"):
#     for lemma in syn.lemmas():
#         print(lemma.name())


# --- Hindi example ---
hindi_texts = ["कुत्ता जानवर है", "बिल्ली जानवर है", "कुत्ता पानी पीता है"]
hindi_corpus = [s.split() for s in hindi_texts]
hindi_model = Word2Vec(
    hindi_corpus, vector_size=10, window=2, min_count=1, sg=1, workers=1, seed=42, epochs=100
)
print(hindi_model.wv.most_similar("कुत्ता", topn=3))
