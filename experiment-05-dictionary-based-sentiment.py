"""
Experiment 05 — Dictionary-based Sentiment
--------------------------------------------
Sum lexical polarity scores; positive, negative and zero
indicate three classes. Negation requires extra rules.

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-05-dictionary-based-sentiment.py
Needs: (main code) only the standard library.
       (SentiWordNet / VADER alternatives) nltk
"""

positive = {"good": 1, "happy": 1, "excellent": 2, "love": 2}
negative = {"bad": -1, "sad": -1, "terrible": -2, "hate": -2}
dictionary = {**positive, **negative}

sentences = [
    "The movie was excellent",
    "I hate this movie",
    "The movie starts today",
]

for text in sentences:
    score = sum(dictionary.get(word, 0) for word in text.lower().split())
    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    print(text, ":", sentiment, score)

# Expected result: Positive +2; Negative -2; Neutral 0.


# --- Alternative implementation (SentiWordNet) ---
# from nltk.corpus import sentiwordnet as swn
#
# text = "This movie is excellent"
# score = 0
# for word in text.lower().split():
#     synsets = list(swn.senti_synsets(word))
#     if synsets:
#         s = synsets[0]
#         score += s.pos_score() - s.neg_score()
# print("Score:", score)
# print("Positive" if score > 0 else "Negative" if score < 0 else "Neutral")


# --- VADER alternative (only if the lexicon is installed) ---
# from nltk.sentiment import SentimentIntensityAnalyzer
#
# sia = SentimentIntensityAnalyzer()
# print(sia.polarity_scores("I love this movie"))


# --- Hindi example ---
hindi_lexicon = {"अच्छा": 1, "खुश": 1, "बढ़िया": 1, "बुरा": -1, "दुखी": -1, "खराब": -1}
hindi_sentences = [
    "आज का दिन अच्छा है",
    "मुझे यह बुरा लगा",
    "आज का दिन है",
]
for text in hindi_sentences:
    score = sum(hindi_lexicon.get(word, 0) for word in text.split())
    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    print(text, ":", sentiment, score)
