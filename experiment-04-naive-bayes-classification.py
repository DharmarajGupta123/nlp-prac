"""
Experiment 04 — Naive Bayes Classification
-------------------------------------------
TF-IDF converts text into features; Naive Bayes chooses
the highest posterior class. Fit only on training data.

Source: NLP_Final_Exam_Guide_Hindi.pdf
Run:  python experiment-04-naive-bayes-classification.py
Needs: scikit-learn
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.naive_bayes import MultinomialNB

texts = [
    "Win free money",
    "Claim your free prize",
    "Congratulations you won cash",
    "Get free rewards",
    "Attend college today",
    "Complete your assignment",
    "Meeting tomorrow morning",
    "Submit your practical file",
]
labels = ["Spam"] * 4 + ["Ham"] * 4

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

test = ["Win free cash", "Complete college assignment"]
actual = ["Spam", "Ham"]
predictions = model.predict(vectorizer.transform(test))

print("Predictions:", predictions)
print("Accuracy:", accuracy_score(actual, predictions))
print(classification_report(actual, predictions, zero_division=0))
print(confusion_matrix(actual, predictions))

# Expected result: Spam, Ham.
# The tiny test set is illustrative only.
# Never fit TF-IDF again on test text.


# --- Hindi example ---
# Same idea, with Hindi texts and Education / Food labels.
# str.split is used as the tokenizer so Hindi words are kept whole.
hindi_texts = [
    "मुझे गणित पसंद है",
    "मुझे विज्ञान पसंद है",
    "मुझे चाय पसंद है",
    "मुझे भोजन पसंद है",
]
hindi_labels = ["Education", "Education", "Food", "Food"]

hindi_vectorizer = TfidfVectorizer(tokenizer=str.split, token_pattern=None)
hindi_X = hindi_vectorizer.fit_transform(hindi_texts)
hindi_model = MultinomialNB()
hindi_model.fit(hindi_X, hindi_labels)
print(hindi_model.predict(hindi_vectorizer.transform(["मुझे चाय पसंद है"])))
