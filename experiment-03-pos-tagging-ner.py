"""
Experiment 03 — POS Tagging and NER
-------------------------------------
POS labels grammar; NER labels named entities.
Dictionary lookup is limited to known words.

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-03-pos-tagging-ner.py
Needs: (main code) only the standard library.
       (spaCy alternative) spacy + en_core_web_sm
"""

text = "Rahul works at Google in Mumbai"

# --- Dictionary-based POS tagging ---
pos_dict = {
    "Rahul": "PROPN",
    "works": "VERB",
    "at": "ADP",
    "Google": "PROPN",
    "in": "ADP",
    "Mumbai": "PROPN",
}

# --- Dictionary-based NER ---
ner_dict = {
    "Rahul": "PERSON",
    "Google": "ORG",
    "Mumbai": "GPE",
}

for word in text.split():
    print(word, pos_dict.get(word, "UNKNOWN"))

for word in text.split():
    if word in ner_dict:
        print(word, ner_dict[word])

# Expected result: Rahul PERSON; Google ORG; Mumbai GPE


# --- Alternative implementation (spaCy) ---
# import spacy
#
# nlp = spacy.load("en_core_web_sm")
# doc = nlp("Rahul works at Google in Mumbai")
# for token in doc:
#     print(token.text, token.pos_)
# for ent in doc.ents:
#     print(ent.text, ent.label_)


# --- Hindi example ---
hindi_text = "राहुल मुंबई जाता है"
hindi_pos = {"राहुल": "PROPN", "मुंबई": "PROPN", "जाता": "VERB", "है": "AUX"}
hindi_ner = {"राहुल": "PERSON", "मुंबई": "GPE"}
for word in hindi_text.split():
    print(word, hindi_pos.get(word, "UNKNOWN"))
for word in hindi_text.split():
    if word in hindi_ner:
        print(word, hindi_ner[word])
