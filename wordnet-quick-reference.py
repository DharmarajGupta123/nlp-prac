"""
WordNet Quick Reference
-----------------------
WordNet is an English lexical database. A synset is a set of
synonymous words representing a concept. Hypernyms are broader
categories; hyponyms are narrower categories.

Source: NLP_Final_Exam_Guide_Hindi.pdf (WordNet quick reference)
Run:  python wordnet-quick-reference.py
Needs: nltk (with the `wordnet` corpus downloaded)
"""

from nltk.corpus import wordnet as wn
from nltk.stem import WordNetLemmatizer

s = wn.synset("dog.n.01")
print(s.definition())
print(s.examples())
print([x.name() for x in s.hypernyms()])
print([x.name() for x in s.hyponyms()])
print(s.wup_similarity(wn.synset("cat.n.01")))

for syn in wn.synsets("good"):
    for lemma in syn.lemmas():
        print(lemma.name(), [a.name() for a in lemma.antonyms()])

print(WordNetLemmatizer().lemmatize("running", pos="v"))

# Expected: definitions and relations for dog; a Wu-Palmer
# similarity score; synonyms and antonyms of good; run.
# SentiWordNet is a separate resource.
