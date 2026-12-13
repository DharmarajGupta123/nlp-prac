"""
Experiment 01 — Text Preprocessing
-----------------------------------
Tokenize, remove stopwords, stem by suffix rules and
lemmatize with WordNet.

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-01-text-preprocessing.py
Needs: nltk (with the `wordnet` corpus downloaded)
"""

import re

from nltk.stem import PorterStemmer, WordNetLemmatizer

text = "The students are studying and learning."

# --- Tokenization ---
tokens = re.findall(r"\b\w+\b", text.lower())
print("Tokens:", tokens)
print("Sentences:", [s.strip() for s in text.split(".") if s.strip()])

# --- Stopword removal ---
stopwords = {"the", "are", "and", "is", "a"}
words = [w for w in tokens if w not in stopwords]
print("Filtered:", words)

# --- Stemming (Porter Stemmer) ---
ps = PorterStemmer()
print("Stemming:", [ps.stem(w) for w in words])

# --- Lemmatization (WordNet) ---
lm = WordNetLemmatizer()
print("Lemmatization:", [lm.lemmatize(w) for w in words])
print("Verb lemma:", lm.lemmatize("studying", pos="v"))

# Expected result:
#   Filtered: ['students', 'studying', 'learning']
#   Verb lemma: study


# --- Hindi example ---
# Dictionary-based root lookup / lemmatization.
# This is a small demonstration, not a full Hindi stemmer.
hindi_text = "मेरा भाई और मेरी बहन स्कूल जाते हैं"
hindi_roots = {
    "मेरा": "मेरा",
    "मेरी": "मेरा",
    "भाई": "भाई",
    "बहन": "बहन",
    "स्कूल": "स्कूल",
    "जाते": "जाना",
    "हैं": "है",
    "और": "और",
}
hindi_words = hindi_text.split()
print("Hindi words:", hindi_words)
print("Hindi roots:", [hindi_roots.get(w, w) for w in hindi_words])
