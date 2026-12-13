"""
Experiment 02 — N-gram Language Model
--------------------------------------
Count sequences of N words.
MLE = count(context + word) / count(context)

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-02-ngram-language-model.py
Needs: (main code) only the standard library.
       (NLTK alternative) nltk
"""

from collections import Counter

text = "I love NLP I love Python I love NLP"
words = text.lower().split()

unigram = Counter(words)
bigram = Counter(zip(words, words[1:]))
trigram = Counter(zip(words, words[1:], words[2:]))

print("Unigram:", unigram)
print("Bigram:", bigram)
print("Trigram:", trigram)

# Predict the next word after the context ("i", "love")
context = ("i", "love")
prediction = {g[2]: n for g, n in trigram.items() if g[:2] == context}
if prediction:
    print("Next word:", max(prediction, key=prediction.get))
    for word, count in prediction.items():
        print(word, count / sum(prediction.values()))

# Expected result: nlp: 2/3; python: 1/3


# --- NLTK MLE alternative (no tokenizer download) ---
# from nltk.lm import MLE
# from nltk.lm.preprocessing import padded_everygram_pipeline
#
# sentences = [s.split() for s in ["i love nlp", "i love python", "i love nlp"]]
# train, vocab = padded_everygram_pipeline(3, sentences)
# m = MLE(3)
# m.fit(train, vocab)
# print(m.score("nlp", ["i", "love"]))


# --- Hindi example ---
hindi_sentences = ["मुझे चाय पसंद है", "मुझे चाय पसंद है", "मुझे किताब पसंद है"]
hindi_counts = Counter()
for s in hindi_sentences:
    hindi_words = s.split()
    for w in zip(hindi_words, hindi_words[1:]):
        hindi_counts[w] += 1
print("Hindi bigrams:", hindi_counts)
